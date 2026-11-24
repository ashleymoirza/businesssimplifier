#!/usr/bin/env python3
"""
BusinessSimplifier Lead CRM
===========================

A local-only, security-first dashboard to run the Lead Engine and manage the
leads it finds — a small CRM with pipeline status, notes and export.

SECURITY BY DESIGN
------------------
* Binds to 127.0.0.1 ONLY — never reachable from your network or the internet.
* Password login (bcrypt hashed; never stored in plain text).
* Server-side sessions with HttpOnly + SameSite=Strict cookies.
* CSRF token required on every state-changing request.
* Login rate-limiting (brute-force protection).
* Strict security headers + a locked-down Content-Security-Policy.
* Parameterised SQL (no injection) and validated inputs.
* Host-header allow-list (blocks DNS-rebinding style attacks).

Run:   python3 app.py            (first run prints a generated password)
       python3 app.py --set-password
       python3 app.py --port 8765
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import secrets
import sqlite3
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

import bcrypt
from fastapi import FastAPI, Request, Response, HTTPException, Depends
from fastapi.responses import HTMLResponse, JSONResponse, StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

# --------------------------------------------------------------------------- #
# Paths + the Lead Engine
# --------------------------------------------------------------------------- #
BASE = Path(__file__).resolve().parent
DB_PATH = BASE / "crm.db"
AUTH_PATH = BASE / "auth.json"
STATIC_DIR = BASE / "static"

sys.path.insert(0, str(BASE.parent / "leadgen"))
import leadgen as engine          # noqa: E402
from categories import CATEGORIES  # noqa: E402

STATUSES = ["new", "contacted", "replied", "booked", "won", "lost"]
ALLOWED_HOSTS = {"127.0.0.1", "localhost", "[::1]", "::1"}


# --------------------------------------------------------------------------- #
# Database
# --------------------------------------------------------------------------- #
def db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_db() -> None:
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS leads (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                name         TEXT NOT NULL,
                category     TEXT,
                phone        TEXT DEFAULT '',
                email        TEXT DEFAULT '',
                email_source TEXT DEFAULT '',
                website      TEXT DEFAULT '',
                address      TEXT DEFAULT '',
                area         TEXT DEFAULT '',
                osm_url      TEXT DEFAULT '',
                lead_score   INTEGER DEFAULT 0,
                status       TEXT DEFAULT 'new',
                notes        TEXT DEFAULT '',
                created_at   TEXT,
                updated_at   TEXT,
                UNIQUE(name, phone)
            )
        """)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_status ON leads(status)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_score ON leads(lead_score)")


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------- #
# Auth
# --------------------------------------------------------------------------- #
def load_auth() -> dict:
    if AUTH_PATH.exists():
        return json.loads(AUTH_PATH.read_text())
    return {}


def save_auth(data: dict) -> None:
    AUTH_PATH.write_text(json.dumps(data))
    AUTH_PATH.chmod(0o600)


def generate_password() -> str:
    # readable but strong: 4 groups of 4 from an unambiguous alphabet
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789"
    groups = ["".join(secrets.choice(alphabet) for _ in range(4)) for _ in range(4)]
    return "-".join(groups)


def set_password(pw: str) -> None:
    h = bcrypt.hashpw(pw.encode(), bcrypt.gensalt(rounds=12)).decode()
    save_auth({"password_hash": h})


SESSIONS: dict[str, dict] = {}
SESSIONS_LOCK = threading.Lock()
LOGIN_ATTEMPTS: dict[str, list[float]] = {}
LOGIN_LOCK = threading.Lock()
SESSION_TTL = 12 * 3600
MAX_ATTEMPTS = 6
ATTEMPT_WINDOW = 900  # 15 min


def new_session() -> tuple[str, str]:
    sid = secrets.token_urlsafe(32)
    csrf = secrets.token_urlsafe(32)
    with SESSIONS_LOCK:
        SESSIONS[sid] = {"csrf": csrf, "exp": time.time() + SESSION_TTL}
    return sid, csrf


def get_session(request: Request) -> Optional[dict]:
    sid = request.cookies.get("bs_session")
    if not sid:
        return None
    with SESSIONS_LOCK:
        s = SESSIONS.get(sid)
        if not s:
            return None
        if s["exp"] < time.time():
            SESSIONS.pop(sid, None)
            return None
        return {"sid": sid, **s}


def require_auth(request: Request) -> dict:
    s = get_session(request)
    if not s:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return s


def require_csrf(request: Request) -> dict:
    s = require_auth(request)
    token = request.headers.get("x-csrf-token", "")
    if not token or not secrets.compare_digest(token, s["csrf"]):
        raise HTTPException(status_code=403, detail="CSRF check failed")
    return s


# --------------------------------------------------------------------------- #
# Scrape jobs (background threads — Overpass takes 30-90s)
# --------------------------------------------------------------------------- #
JOBS: dict[str, dict] = {}
JOBS_LOCK = threading.Lock()


def job_set(job_id: str, **kw: Any) -> None:
    with JOBS_LOCK:
        JOBS.setdefault(job_id, {}).update(kw)


def job_get(job_id: str) -> Optional[dict]:
    with JOBS_LOCK:
        j = JOBS.get(job_id)
        return dict(j) if j else None


def run_scrape(job_id: str, area: str, category: str, limit: int,
               enrich: bool, deep: bool) -> None:
    try:
        job_set(job_id, status="running", stage="Locating area…", progress=10)
        bbox, display = engine.geocode_area(area)

        cat = CATEGORIES.get(category)
        if not cat:
            raise ValueError(f"Unknown category: {category}")

        job_set(job_id, stage="Searching OpenStreetMap…", progress=30,
                resolved=display)
        query = engine.build_query(bbox, cat["tags"])
        elements = engine.fetch_overpass(query, verbose=False, timeout=45,
                                         deadline_s=150)

        job_set(job_id, stage=f"Found {len(elements)} listings, cleaning…",
                progress=50)
        records = engine.normalize(elements, category, area)
        records.sort(key=lambda r: (bool(r["website"]), bool(r["phone"])),
                     reverse=True)
        records = records[:limit]

        if enrich and records:
            job_set(job_id, stage=f"Reading public contact pages (0–{len(records)})…",
                    progress=65)
            engine.enrich(records, verbose=False, deep=deep)

        for r in records:
            r["lead_score"] = engine.score(r)

        job_set(job_id, stage="Saving to your CRM…", progress=90)
        saved = save_leads(records)

        with_phone = sum(1 for r in records if r["phone"])
        with_email = sum(1 for r in records if r["email"])
        job_set(job_id, status="done", stage="Complete", progress=100,
                results=records, count=len(records), saved=saved,
                with_phone=with_phone, with_email=with_email)
    except SystemExit as e:                      # engine raises SystemExit on busy servers
        job_set(job_id, status="error", stage="Failed", progress=100,
                error=str(e) or "The OpenStreetMap servers are busy. Try again in a minute.")
    except Exception as e:                       # noqa: BLE001
        job_set(job_id, status="error", stage="Failed", progress=100,
                error=f"{type(e).__name__}: {e}")


def save_leads(records: list[dict]) -> int:
    ts = now_iso()
    added = 0
    with db() as conn:
        for r in records:
            cur = conn.execute("""
                INSERT OR IGNORE INTO leads
                (name, category, phone, email, email_source, website, address,
                 area, osm_url, lead_score, status, notes, created_at, updated_at)
                VALUES (?,?,?,?,?,?,?,?,?,?, 'new', '', ?, ?)
            """, (r.get("name", ""), r.get("category", ""), r.get("phone", ""),
                  r.get("email", ""), r.get("email_source", ""),
                  r.get("website", ""), r.get("address", ""), r.get("area", ""),
                  r.get("osm_url", ""), int(r.get("lead_score", 0) or 0), ts, ts))
            added += cur.rowcount
    return added


# --------------------------------------------------------------------------- #
# API models
# --------------------------------------------------------------------------- #
class LoginIn(BaseModel):
    password: str = Field(min_length=1, max_length=200)


class ScrapeIn(BaseModel):
    area: str = Field(min_length=2, max_length=80)
    category: str = Field(min_length=1, max_length=60)
    limit: int = Field(default=50, ge=1, le=500)
    enrich: bool = True
    deep: bool = False


class LeadPatch(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = Field(default=None, max_length=4000)


# --------------------------------------------------------------------------- #
# App
# --------------------------------------------------------------------------- #
app = FastAPI(title="BusinessSimplifier Lead CRM", docs_url=None,
              redoc_url=None, openapi_url=None)


@app.middleware("http")
async def security(request: Request, call_next):
    host = (request.headers.get("host") or "").split(":")[0]
    if host not in ALLOWED_HOSTS:
        return JSONResponse({"detail": "Forbidden host"}, status_code=403)
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
        "img-src 'self' data:; connect-src 'self'; object-src 'none'; "
        "base-uri 'none'; form-action 'self'; frame-ancestors 'none'"
    )
    return response


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    return HTMLResponse((STATIC_DIR / "index.html").read_text())


@app.get("/api/session")
def api_session(request: Request):
    s = get_session(request)
    if not s:
        return {"authed": False}
    return {"authed": True, "csrf": s["csrf"]}


@app.post("/api/login")
def api_login(body: LoginIn, request: Request, response: Response):
    ip = request.client.host if request.client else "?"
    now = time.time()
    with LOGIN_LOCK:
        attempts = [t for t in LOGIN_ATTEMPTS.get(ip, []) if now - t < ATTEMPT_WINDOW]
        if len(attempts) >= MAX_ATTEMPTS:
            raise HTTPException(status_code=429,
                                detail="Too many attempts. Wait 15 minutes.")
    auth = load_auth()
    ok = False
    if auth.get("password_hash"):
        ok = bcrypt.checkpw(body.password.encode(), auth["password_hash"].encode())
    if not ok:
        with LOGIN_LOCK:
            LOGIN_ATTEMPTS.setdefault(ip, []).append(now)
        raise HTTPException(status_code=401, detail="Incorrect password")
    with LOGIN_LOCK:
        LOGIN_ATTEMPTS.pop(ip, None)
    sid, csrf = new_session()
    response.set_cookie("bs_session", sid, httponly=True, samesite="strict",
                        max_age=SESSION_TTL, path="/")
    return {"ok": True, "csrf": csrf}


@app.post("/api/logout")
def api_logout(request: Request, response: Response, _: dict = Depends(require_auth)):
    sid = request.cookies.get("bs_session")
    if sid:
        with SESSIONS_LOCK:
            SESSIONS.pop(sid, None)
    response.delete_cookie("bs_session", path="/")
    return {"ok": True}


@app.get("/api/categories")
def api_categories(_: dict = Depends(require_auth)):
    return [{"key": k, "label": v["label"], "angle": v.get("angle", "")}
            for k, v in sorted(CATEGORIES.items(), key=lambda kv: kv[1]["label"])]


@app.post("/api/scrape")
def api_scrape(body: ScrapeIn, _: dict = Depends(require_csrf)):
    job_id = secrets.token_urlsafe(12)
    job_set(job_id, status="queued", stage="Queued", progress=0,
            created=now_iso(), area=body.area, category=body.category)
    threading.Thread(target=run_scrape, args=(job_id, body.area, body.category,
                                              body.limit, body.enrich, body.deep),
                     daemon=True).start()
    return {"job_id": job_id}


@app.get("/api/jobs/{job_id}")
def api_job(job_id: str, _: dict = Depends(require_auth)):
    j = job_get(job_id)
    if not j:
        raise HTTPException(status_code=404, detail="Unknown job")
    return j


@app.get("/api/leads")
def api_leads(_: dict = Depends(require_auth), search: str = "", status: str = "",
              sort: str = "lead_score"):
    col = {"lead_score": "lead_score", "name": "name", "created": "created_at",
           "status": "status"}.get(sort, "lead_score")
    sql = "SELECT * FROM leads WHERE 1=1"
    params: list[Any] = []
    if search:
        sql += " AND (name LIKE ? OR email LIKE ? OR phone LIKE ? OR area LIKE ? OR address LIKE ?)"
        like = f"%{search}%"
        params += [like, like, like, like, like]
    if status and status in STATUSES:
        sql += " AND status = ?"
        params.append(status)
    sql += f" ORDER BY {col} DESC, name ASC LIMIT 1000"
    with db() as conn:
        rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    return rows


@app.patch("/api/leads/{lead_id}")
def api_patch(lead_id: int, body: LeadPatch, _: dict = Depends(require_csrf)):
    sets, params = [], []
    if body.status is not None:
        if body.status not in STATUSES:
            raise HTTPException(status_code=400, detail="Bad status")
        sets.append("status = ?")
        params.append(body.status)
    if body.notes is not None:
        sets.append("notes = ?")
        params.append(body.notes)
    if not sets:
        raise HTTPException(status_code=400, detail="Nothing to update")
    sets.append("updated_at = ?")
    params.append(now_iso())
    params.append(lead_id)
    with db() as conn:
        cur = conn.execute(f"UPDATE leads SET {', '.join(sets)} WHERE id = ?", params)
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Lead not found")
    return {"ok": True}


@app.delete("/api/leads/{lead_id}")
def api_delete(lead_id: int, _: dict = Depends(require_csrf)):
    with db() as conn:
        cur = conn.execute("DELETE FROM leads WHERE id = ?", (lead_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Lead not found")
    return {"ok": True}


@app.get("/api/stats")
def api_stats(_: dict = Depends(require_auth)):
    with db() as conn:
        total = conn.execute("SELECT COUNT(*) c FROM leads").fetchone()["c"]
        by = {r["status"]: r["c"] for r in conn.execute(
            "SELECT status, COUNT(*) c FROM leads GROUP BY status").fetchall()}
        with_email = conn.execute(
            "SELECT COUNT(*) c FROM leads WHERE email != ''").fetchone()["c"]
        with_phone = conn.execute(
            "SELECT COUNT(*) c FROM leads WHERE phone != ''").fetchone()["c"]
        recent = [dict(r) for r in conn.execute(
            "SELECT name, area, status, lead_score FROM leads "
            "ORDER BY id DESC LIMIT 8").fetchall()]
    return {"total": total, "by_status": by, "with_email": with_email,
            "with_phone": with_phone, "recent": recent, "statuses": STATUSES}


@app.get("/api/export.csv")
def api_export(_: dict = Depends(require_auth)):
    with db() as conn:
        rows = [dict(r) for r in conn.execute(
            "SELECT name, category, phone, email, email_source, website, address,"
            " area, lead_score, status, notes, created_at FROM leads "
            "ORDER BY lead_score DESC").fetchall()]
    buf = io.StringIO()
    if rows:
        w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    buf.seek(0)
    return StreamingResponse(iter([buf.read()]), media_type="text/csv",
                             headers={"Content-Disposition":
                                      'attachment; filename="leads.csv"'})


app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# --------------------------------------------------------------------------- #
# Entrypoint
# --------------------------------------------------------------------------- #
def main() -> None:
    ap = argparse.ArgumentParser(description="BusinessSimplifier Lead CRM")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--set-password", action="store_true")
    args = ap.parse_args()

    init_db()

    if args.set_password:
        pw = input("New dashboard password: ").strip()
        if len(pw) < 8:
            print("Password must be at least 8 characters.")
            return
        set_password(pw)
        print("Password updated.")
        return

    if not load_auth().get("password_hash"):
        pw = generate_password()
        set_password(pw)
        print("\n" + "=" * 62)
        print("  FIRST RUN — your dashboard password (write it down):")
        print(f"\n      {pw}\n")
        print("  You'll need this to log in. Change it any time with:")
        print("      python3 app.py --set-password")
        print("=" * 62 + "\n")

    import uvicorn
    print(f"\n  Lead CRM running at:  http://127.0.0.1:{args.port}")
    print("  (Local only — not reachable from the internet.)")
    print("  Press Ctrl+C to stop.\n")
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
