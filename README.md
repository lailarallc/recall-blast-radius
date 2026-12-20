# Recall Blast Radius

Answers "how big is our recall?" in seconds instead of days — an interactive lot-genealogy tracer for specialty food brands.

**Live:** https://recall.lailarallc.com

## What it does

A food recall is a graph problem. Pick an ingredient lot, a production run, or a packaging lot and watch the contamination propagate forward through the genealogy: ingredient → batch → finished-goods lot → case → shipment → DC → retailer → store. The scope panel updates live: units still in channel, estimated sold-through, disposal and logistics cost, and the trading-partner notification list.

Three preset scenarios show how blast radius scales non-linearly with where in the BOM the contamination sits:

- **Scenario A — Single ingredient lot:** one input, one product line, bounded impact
- **Scenario B — Shared ingredient across lines:** one chili lot, 14 SKUs, 2 product lines — the gut-punch case
- **Scenario C, packaging lot:** one lot of bottle caps that Cinderhaven buys and supplies to both co-packers; all 10 Artisan Sauces, 20 lots

Each scenario produces: units in channel, estimated sold-through, direct cost range (disposal + freight + retailer handling + admin), and the notification list. An FSMA 204 KDE/CTE mapping table shows which Key Data Elements at which Critical Tracking Events the data captures and where the gaps are.

## Why it matters

If the honest answer to "what's our blast radius?" is "give us three days," product keeps selling through the whole time. For foods on FDA's Food Traceability List, FSMA 204 lets FDA require lot-level records within 24 hours ([21 CFR 1.1455(c)](https://www.ecfr.gov/current/title-21/part-1/section-1.1455), opened 2026-12-06); FDA may not enforce it before July 20, 2028 ([FDA](https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods), opened 2026-12-06). Scoping the recall in hours instead of days directly reduces units to dispose, retailers to notify unnecessarily, and administrative cost. The same genealogy backbone is what FSMA 204 traceability compliance requires.

Built on the Cinderhaven synthetic dataset — a specialty food brand doing $33.2M TTM revenue (retail scan, through 2025-12-27), 50 SKUs across 5 product lines and 6 contracted retailers. Data is synthetic; methodology and deliverables are real.

## Quick start

Prerequisites: Python 3.12+. The three preset scenarios need no database.

```bash
# 1. Install Python deps
python -m venv .venv && source .venv/bin/activate   # Windows: .venv/Scripts/activate
pip install -r requirements.txt

# 2. Build the scenario cache from the generator (seed=400), no database
python pipeline/build_cache.py --from-seed

# 3. Start the API
uvicorn api.main:app --reload

# 4. Serve the frontend (static, no build step), in a second terminal
cd frontend && python -m http.server 3000
```

### With a database

`/api/trace` and `/api/lots`, which trace any lot beyond the presets, read PostgreSQL. Its programs (`initdb`, `pg_ctl`, `createdb`) must be on PATH.

```bash
# 1. Make and start a local PostgreSQL: port 55441, this machine only, no password
initdb -D ~/pgdata/recall -U postgres --auth=trust -E UTF8 --locale=C
pg_ctl -D ~/pgdata/recall -o "-p 55441" -l ~/pgdata/recall.log -w start
createdb -h localhost -p 55441 -U postgres recall_blast_radius

# 2. Load genealogy data (DDL + seeded rows, seed=400)
export DATABASE_URL=postgresql://postgres@localhost:55441/recall_blast_radius
python -m pipeline.seed

# 3. Build dbt models (fct_blast_radius, fct_blast_radius_scope)
sed 's/port: 5432/port: 55441/' data/profiles.yml.example > data/profiles.yml
(cd data && dbt run)

# 4. Start the API in this terminal, where DATABASE_URL is set
uvicorn api.main:app --reload

# Stop the database when done
pg_ctl -D ~/pgdata/recall stop
```

Run tests with `pytest`. Deploys to Fly.io via `fly.toml` (Fly builds the API image from `Dockerfile` on its own servers).

## Tech stack

- **Python** — FastAPI + Uvicorn traversal API, NetworkX for graph construction and scope computation
- **PostgreSQL** — lot genealogy tables, recursive-CTE forward trace (`data/schema/`)
- **dbt** — genealogy models layered on the platform (`data/models/`)
- **Dagster** — asset integration with the wider Cinderhaven platform (`pipeline/assets.py`); standalone scripts (`pipeline/seed.py`, `pipeline/build_cache.py`) run without a Dagster instance
- **D3 v7** — force-layout blast-radius visualization, vanilla JS frontend with no build step
- **Deploy** — Fly.io

## Project structure

```
api/        FastAPI app (routers/trace.py — /api/scenarios, /api/trace, /api/lots; main.py — /health)
pipeline/   Genealogy generator (seed=400), seed loader, scenario cache builder, Dagster assets
data/       dbt project: staging + genealogy models, DDL, recursive trace SQL
frontend/   Static site: index.html + D3 graph (src/graph.js, src/app.js)
tests/      pytest suite (graph logic, API, scenario C, client mode, prod guard); no database needed
```

## Data contract

**Canonical baseline:** 50 SKUs · 5 product lines (AS·PS·SC·DG·SB) · 6 retailers (national mass retailer·club retailer·natural grocer·regional natural grocer·conventional grocer·Regional Group) · 10 channels (6 retail + Distributor A·Distributor B·Distributor C + DTC)

Extends canonical with: ingredient lots · production batches · finished-goods lots · case-level allocation. Genealogy seed (seed=400) is isolated from platform streams per Cinderhaven canonical governance, registered in `CINDERHAVEN_CANONICAL.md` with drift-guard coverage.

## License

MIT

---

Built by [Lailara LLC](https://lailarallc.com): data and process hygiene for data operations, AI auditing and training, and business intelligence.
