#!/usr/bin/env python3
"""
BusinessSimplifier Lead Engine
==============================

A free, legal lead-generation tool for South African small businesses.

It finds local businesses from OpenStreetMap (open public data), pulls out the
contact details that are already public (phone, website, address, email), and
writes a clean, scored CSV you can work from or import into a CRM.

It does NOT scrape Apollo, LinkedIn, or any paid database. It reads public
business listings and public website contact pages only.

Usage
-----
  python3 leadgen.py --list-categories
  python3 leadgen.py --area "Cape Town" --category dentists --limit 100
  python3 leadgen.py --area "Stellenbosch" --category restaurants --limit 50 --enrich
  python3 leadgen.py --area "Pretoria" --category home_services --limit 80 --out ../output/pretoria-trades.csv

Notes
-----
* Geocoding uses Nominatim; listings use Overpass. Both are free OSM services,
  so the tool is deliberately polite: it waits between requests and sends a
  clear contact user-agent. Please keep --limit sensible.
* Website enrichment only fetches a handful of public pages (home + contact)
  with a short delay between each. Respect a site's robots/terms; this is meant
  for light, public contact info.
"""

import argparse
import csv
import os
import re
import sys
import time
from urllib.parse import urljoin, urlparse

import requests

try:
    from categories import CATEGORIES, all_keys, resolve
except ImportError:  # allow running from anywhere
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from categories import CATEGORIES, all_keys, resolve

UA = ("BusinessSimplifier-LeadEngine/1.0 "
      "(+https://businesssimplifier.co.za; contact: hello@businesssimplifier.co.za)")

NOMINATIM = "https://nominatim.openstreetmap.org/search"

OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
    "https://overpass.openstreetmap.fr/api/interpreter",
    "https://overpass.osm.jp/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
]

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
# South African numbers: +27... or 0...
PHONE_RE = re.compile(r"(?:\+27|0)[\s\-]?(?:\d[\s\-]?){8,9}\d")

# Emails that are never useful for outreach.
EMAIL_BLOCKLIST = (
    "sentry", "wixpress", "example.com", "domain.com", "yourdomain",
    "email.com", "sentry.io", "@2x", ".png", ".jpg", ".jpeg", ".gif",
    ".webp", ".svg", "godaddy", "wordpress", "cloudflare", "schema.org",
)

CONTACT_PATHS = ["", "/contact", "/contact-us", "/contactus", "/about",
                 "/about-us", "/get-in-touch", "/enquire", "/book"]


# --------------------------------------------------------------------------- #
# Step 1 — turn an area name into a bounding box
# --------------------------------------------------------------------------- #
def geocode_area(area):
    params = {"q": area, "format": "json", "limit": 1, "countrycodes": "za"}
    r = requests.get(NOMINATIM, params=params,
                     headers={"User-Agent": UA}, timeout=30)
    r.raise_for_status()
    data = r.json()
    if not data:
        raise SystemExit(f"Could not find that area in South Africa: {area!r}")
    hit = data[0]
    south, north, west, east = (float(x) for x in hit["boundingbox"])
    return (south, west, north, east), hit["display_name"]


# --------------------------------------------------------------------------- #
# Step 2 — query OpenStreetMap for the businesses
# --------------------------------------------------------------------------- #
def build_query(bbox, osm_tags):
    s, w, n, e = bbox
    parts = []
    for tag in osm_tags:
        key, _, val = tag.partition("=")
        parts.append(f'node["{key}"="{val}"]({s},{w},{n},{e});')
        parts.append(f'way["{key}"="{val}"]({s},{w},{n},{e});')
    body = "\n  ".join(parts)
    return ("[out:json][timeout:150];\n(\n  " + body + "\n);\nout center tags;")


def fetch_overpass(query, verbose=True, timeout=60, deadline_s=210):
    """Query Overpass, cycling mirrors until we get an answer or run out of time.

    The free Overpass servers are busy and return 502/504 or time out
    intermittently, so we retry across mirrors. `deadline_s` bounds the total
    wait so callers (e.g. the dashboard) fail fast with a clear message rather
    than hanging.
    """
    last_err = None
    start = time.time()
    rnd = 0
    while time.time() - start < deadline_s:
        rnd += 1
        for ep in OVERPASS_ENDPOINTS:
            if time.time() - start >= deadline_s:
                break
            try:
                if verbose:
                    print(f"  [round {rnd}] querying {urlparse(ep).netloc} ...",
                          flush=True)
                r = requests.post(ep, data={"data": query},
                                  headers={"User-Agent": UA}, timeout=timeout)
                if r.status_code == 200:
                    return r.json().get("elements", [])
                last_err = f"HTTP {r.status_code} from {urlparse(ep).netloc}"
            except Exception as exc:  # noqa: BLE001
                last_err = f"{type(exc).__name__} from {urlparse(ep).netloc}"
            if verbose:
                print(f"      {last_err}; next ...", flush=True)
            time.sleep(1)
        time.sleep(2)
    raise SystemExit(
        "The free OpenStreetMap servers are busy right now "
        f"(last: {last_err}).\nWait a minute and try again — they're intermittent.")


def _addr(tags):
    parts = [
        tags.get("addr:housenumber"), tags.get("addr:street"),
        tags.get("addr:suburb"), tags.get("addr:city"),
        tags.get("addr:postcode"),
    ]
    return ", ".join(p for p in parts if p)


def normalize(elements, category_key, area_name):
    seen = set()
    out = []
    for el in elements:
        t = el.get("tags", {})
        name = (t.get("name") or t.get("operator") or "").strip()
        if not name:
            continue
        lat = el.get("lat") or el.get("center", {}).get("lat")
        lon = el.get("lon") or el.get("center", {}).get("lon")
        phone = (t.get("phone") or t.get("contact:phone")
                 or t.get("contact:mobile") or t.get("mobile"))
        website = (t.get("website") or t.get("contact:website")
                   or t.get("url"))
        email = (t.get("email") or t.get("contact:email"))
        dedupe_key = (name.lower(), (phone or "").strip())
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)
        out.append({
            "name": name,
            "category": category_key,
            "phone": (phone or "").strip(),
            "email": (email or "").strip(),
            "email_source": "osm" if email else "",
            "website": (website or "").strip(),
            "address": _addr(t),
            "area": area_name,
            "lat": lat or "",
            "lon": lon or "",
            "osm_id": el.get("id", ""),
            "osm_url": f"https://www.openstreetmap.org/{el.get('type','node')}/{el.get('id','')}",
        })
    return out


# --------------------------------------------------------------------------- #
# Step 3 — enrichment: public contact pages + email pattern guessing
# --------------------------------------------------------------------------- #
def _clean_email(e):
    e = e.strip().strip(".,;:()<>\"'").lower()
    if any(b in e for b in EMAIL_BLOCKLIST):
        return None
    if len(e) > 80 or ".." in e:
        return None
    return e


def extract_from_site(url, session, deep=False):
    emails, phones = set(), set()
    if not url:
        return emails, phones
    base = url if url.startswith("http") else "http://" + url
    paths = CONTACT_PATHS if deep else [""]
    for path in paths:
        try:
            target = urljoin(base, path)
            r = session.get(target, timeout=12,
                            headers={"User-Agent": UA}, allow_redirects=True)
            ctype = r.headers.get("content-type", "")
            if r.status_code == 200 and "text" in ctype:
                text = r.text
                for m in EMAIL_RE.findall(text):
                    c = _clean_email(m)
                    if c:
                        emails.add(c)
                for m in PHONE_RE.findall(text):
                    phones.add(re.sub(r"[\s\-]", "", m))
        except Exception:  # noqa: BLE001
            pass
        time.sleep(0.4)
        if emails and not deep:
            break
    return emails, phones


def guess_emails(website):
    if not website:
        return []
    host = urlparse(website if website.startswith("http") else "http://" + website).netloc
    host = host.lower().lstrip("www.")
    if not host or "." not in host:
        return []
    return [f"{p}@{host}" for p in ("info", "hello", "admin", "sales", "enquiries")]


def enrich(records, verbose=True, deep=False):
    session = requests.Session()
    total = len(records)
    for i, rec in enumerate(records, 1):
        if verbose and i % 10 == 0:
            print(f"  enriching {i}/{total} ...", flush=True)
        if rec["email"]:
            continue
        if rec["website"]:
            emails, phones = extract_from_site(rec["website"], session, deep=deep)
            if emails:
                rec["email"] = sorted(emails, key=len)[0]
                rec["email_source"] = "website"
                if not rec["phone"] and phones:
                    rec["phone"] = sorted(phones)[0]
                continue
            guesses = guess_emails(rec["website"])
            if guesses:
                rec["email"] = guesses[0]
                rec["email_source"] = "guessed"
    return records


# --------------------------------------------------------------------------- #
# Step 4 — score and write
# --------------------------------------------------------------------------- #
def score(rec):
    s = 0
    if rec["phone"]:
        s += 30
    if rec["website"]:
        s += 25
    if rec["email_source"] == "website":
        s += 35
    elif rec["email_source"] == "osm":
        s += 30
    elif rec["email_source"] == "guessed":
        s += 12
    if rec["address"]:
        s += 10
    return min(s, 100)


COLUMNS = ["lead_score", "name", "category", "phone", "email", "email_source",
           "website", "address", "area", "lat", "lon", "osm_url"]


def write_csv(records, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    records.sort(key=lambda r: r["lead_score"], reverse=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in records:
            w.writerow(r)
    return path


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser(
        description="Free, legal lead generation for South African small businesses.")
    ap.add_argument("--area", help='Town or region, e.g. "Cape Town", "Sandton"')
    ap.add_argument("--category", help="Category key (see --list-categories)")
    ap.add_argument("--tags", help='Custom OSM tags, comma-separated, e.g. "amenity=cafe"')
    ap.add_argument("--limit", type=int, default=100, help="Max leads (default 100)")
    ap.add_argument("--enrich", action="store_true",
                    help="Visit public contact pages to find emails")
    ap.add_argument("--deep", action="store_true",
                    help="With --enrich, also try /about, /book etc.")
    ap.add_argument("--out", help="Output CSV path")
    ap.add_argument("--list-categories", action="store_true")
    args = ap.parse_args()

    if args.list_categories:
        print("\nAvailable categories:\n")
        for k in all_keys():
            c = CATEGORIES[k]
            print(f"  {k:20s}  {c['label']}")
        print()
        return

    if not args.area:
        ap.error("--area is required (or use --list-categories)")

    if args.tags:
        osm_tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        cat_key = "custom"
        cat_label = "Custom"
    elif args.category:
        cat = resolve(args.category)
        if not cat:
            raise SystemExit(f"Unknown category {args.category!r}. "
                             f"Run with --list-categories to see options.")
        osm_tags = cat["tags"]
        cat_key = args.category
        cat_label = cat["label"]
    else:
        ap.error("provide --category or --tags")

    print(f"\nBusinessSimplifier Lead Engine")
    print(f"  category : {cat_label} ({cat_key})")
    print(f"  area     : {args.area}")

    bbox, display = geocode_area(args.area)
    print(f"  resolved : {display}")
    print(f"  bbox     : {bbox}")

    query = build_query(bbox, osm_tags)
    elements = fetch_overpass(query)
    print(f"  found    : {len(elements)} raw listings")

    records = normalize(elements, cat_key, args.area)
    print(f"  usable   : {len(records)} named businesses")

    # Prefer leads that already have a phone or website, then cap to --limit
    # BEFORE enriching so we only fetch the pages we actually need.
    records.sort(key=lambda r: (bool(r["website"]), bool(r["phone"])),
                 reverse=True)
    records = records[: args.limit]

    if args.enrich:
        print(f"  enriching {len(records)} leads (this can take a while)...")
        enrich(records, deep=args.deep)

    for r in records:
        r["lead_score"] = score(r)

    out = args.out or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "output",
        f"{args.area.lower().replace(' ', '-')}-{cat_key}.csv")
    path = write_csv(records, out)

    with_phone = sum(1 for r in records if r["phone"])
    with_email = sum(1 for r in records if r["email"])
    print(f"\n  DONE. {len(records)} leads written to:\n    {os.path.abspath(path)}")
    print(f"  with phone: {with_phone}   with email: {with_email}")
    print(f"  tip: open the CSV in Google Sheets or Excel and sort by lead_score.\n")


if __name__ == "__main__":
    main()
