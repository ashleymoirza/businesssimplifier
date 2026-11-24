# BusinessSimplifier Lead CRM

A local dashboard to run the Lead Engine and manage the leads it finds —
a small CRM with pipeline status, notes, and CSV export.

## How to start it

Open **Terminal** (⌘ + Space, type "Terminal", Enter), then:

    cd ~/Projects/speed-2-lead/crm
    ./start.sh

It opens in your browser at **http://127.0.0.1:8765**.

To stop it, go back to Terminal and press **Ctrl + C**.

## How to log in

The **first time** you start it, the Terminal prints a password, like:

    ==============================================================
      FIRST RUN — your dashboard password (write it down):

          ABCD-EFGH-JKLM-NPQR

      You'll need this to log in. Change it any time with:
          python3 app.py --set-password
    ==============================================================

Copy that password and paste it into the login box. Write it down — it's not
shown again. To change it later:

    python3 app.py --set-password

## What you can do

- **Dashboard** — totals and your pipeline at a glance.
- **Find Leads** — pick an area (e.g. "Cape Town") and a category (e.g.
  "Dentists"), set how many, and run it. It searches public business listings,
  finds emails on their websites, and saves them to your CRM automatically.
- **Pipeline** — every saved lead. Search, filter by status, click a row to
  open it: set the status (new → contacted → replied → booked → won/lost), add
  notes, and jump straight to WhatsApp / email / their website.
- **Export CSV** — bottom of the sidebar; downloads everything.

## Why this is secure

- It runs on **127.0.0.1 only** — that means your own Mac. It is **not**
  reachable from your Wi-Fi, your network, or the internet. There is no
  external attack surface at all.
- Password login (bcrypt-hashed — never stored as plain text).
- Signed sessions in **HttpOnly, SameSite=Strict** cookies.
- **CSRF protection** on every action that changes data.
- **Login rate-limiting** — 6 tries, then a 15-minute lockout.
- Strict security headers and a locked-down Content-Security-Policy.
- All database queries are parameterised (no SQL injection).
- Data lives in one local file: `crm.db` (nothing is sent anywhere).

## Files

    app.py            the server (FastAPI)
    static/           the dashboard UI (index.html, styles.css, app.js)
    start.sh          one-command launcher
    crm.db            your leads (created on first run)
    auth.json         your password hash (created on first run; keep private)

## Notes

- The search uses the free OpenStreetMap servers, which are sometimes busy. If a
  search fails, wait a minute and try again — it retries automatically.
- "Find emails on their websites" visits public contact pages politely (a short
  delay between each). Keep "How many" sensible.
- POPIA: use these business contacts only for relevant business outreach, and
  always offer an easy opt-out (see the Outreach Plan PDF).
