# BusinessSimplifier Lead Engine

A free, legal lead-generation tool for South African small businesses.

It finds local businesses from **OpenStreetMap** (open public data), pulls the
contact details that are already public (phone, website, address, email), and
writes a clean, scored CSV you can work from or import into a CRM.

It does **not** scrape Apollo, LinkedIn, or any paid database. It reads public
business listings and public website contact pages only.

---

## Quick start (copy and paste)

Open Terminal, then:

```
cd ~/Projects/speed-2-lead/leadgen
python3 leadgen.py --area "Cape Town" --category dentists --limit 50 --enrich
```

When it finishes it prints the path to a CSV file. Open that file in Numbers,
Excel or Google Sheets. Sort by the `lead_score` column — the best leads are at
the top.

### Or use the one-command starter

From the project folder:

```
./run.sh "Cape Town"
```

That generates a starter pack across the six highest-value categories at once.

---

## See all the categories

```
python3 leadgen.py --list-categories
```

Categories include restaurants, salons, dentists, doctors, physios, vets, gyms,
estate agents, lawyers, accountants, insurance, car dealers, home services
(plumbers/electricians), guesthouses, photographers, spas, pet services, events
and retail.

---

## Common options

| Option | What it does |
| --- | --- |
| `--area "Pretoria"` | The town or region to search (South Africa). |
| `--category dentists` | Which type of business to find. |
| `--limit 100` | How many leads to keep (default 100). |
| `--enrich` | Visit each business's public website to find a real email. |
| `--deep` | With `--enrich`, also check /about, /book, etc. (slower, better hit rate). |
| `--out myleads.csv` | Where to save the CSV. |

Examples:

```
python3 leadgen.py --area "Sandton" --category estate_agents --limit 80 --enrich
python3 leadgen.py --area "Durban" --category home_services --limit 120 --enrich --deep
python3 leadgen.py --area "Bloemfontein" --category salons --limit 60 --out ../output/bloem-salons.csv
```

---

## What's in the CSV

| Column | Meaning |
| --- | --- |
| `lead_score` | 0–100. Higher = more contactable = better lead. |
| `name` | Business name. |
| `category` | The category you searched. |
| `phone` | Public phone number (if listed). |
| `email` | Public email, or a best-guess address. |
| `email_source` | `osm` (listed), `website` (found on their site), or `guessed`. |
| `website` | Their website. |
| `address` | Street address (if listed). |
| `area` | The area you searched. |
| `lat` / `lon` | Map coordinates. |
| `osm_url` | Link to the listing on OpenStreetMap. |

**About `guessed` emails:** when a business has a website but no public email,
the tool suggests `info@theirdomain.co.za`. These are *not verified* — use them
carefully and expect some bounce.

---

## Being a good citizen (please read)

- The free OpenStreetMap servers are shared and busy. Keep `--limit` sensible
  and don't hammer the tool in a loop.
- Enrichment visits public contact pages with a short delay between each one.
  That's fine for light use. Don't point it at a site you don't have permission
  to read, and respect a site's terms of use.
- Emails you collect are personal information. Under South Africa's **POPIA**
  you may only use them for legitimate, relevant business contact, must keep
  them secure, and must let people opt out. See the outreach plan PDF for how
  to do that properly.

---

## If it says the Overpass servers are busy

That's normal — the free servers return "busy" errors now and then. Just wait a
minute and run the command again. The tool automatically tries several servers
and retries for you.

---

## Where things live

```
speed-2-lead/
├── leadgen/
│   ├── leadgen.py        ← the tool
│   └── categories.py     ← the category list
├── output/               ← your CSV lead files land here
├── site/                 ← your website (open index.html)
├── docs/                 ← the written plans (also delivered as PDFs)
└── run.sh                ← one-command starter
```
