# CLAUDE.md — recall-blast-radius

Interactive lot-genealogy tracer: pick a lot, see how far a recall reaches
(cases in channel, sold-through, direct cost, retailers to notify).
Live at https://recall.lailarallc.com. Cinderhaven extension, seed=400.

Read PLAN.md, HANDOFF.md, DECISIONS.md and FAILURES.md before any work.

## Stack

- API: FastAPI + Uvicorn on Fly.io (`api/`, `Dockerfile`, `fly.toml`,
  `requirements-api.txt`). Deploys on push to main (`fly-deploy.yml`).
- Graph and scope logic: NetworkX (`pipeline/graph.py`, `pipeline/labels.py`).
- Data: Postgres `genealogy` + standalone `raw` stubs (D-008, D-018), dbt
  models in `data/models/`, generator `pipeline/generate_genealogy.py`.
- Frontend: static HTML + D3 v7, no build step (`frontend/`). Deploys to
  Cloudflare Pages on push to main when `frontend/**` changes.
- Client mode: `client_mode.py` on the shared `lailara_engagement` lib.

## Run and test

- Tests: `python -m pytest tests -q`. No test needs a database.
  CI runs `python -m pytest tests/test_client_mode.py -q` (client-mode.yml)
  and `python scripts/check_canonical_drift.py` (canonical-drift.yml).
- API locally: `python -m uvicorn api.main:app --reload` (D-011: never bare `uvicorn`).
- `/api/scenarios` serves the committed `pipeline/cache/scenario_graphs.json`
  (D-010); rebuild it with `python pipeline/build_cache.py --from-seed`.

## Rules for this repo

- localhost:5432 may be a tunnel to production. Clear `DATABASE_URL` and the
  PG* variables before running anything, and never run `pipeline/seed.py`,
  `pipeline/build_cache.py` (without `--from-seed`) or dbt against a real target.
- Vendored files are edited only at their source: `pipeline/prod_guard.py`
  (fleet-ops), `reference/canonical_values.json` and `reference/supersedes.txt`
  (from the platform via `scripts/refresh_canonical.py`), and the fleet labels
  in `reference/retailer_display_labels.json`.
- Every figure on the page must come from the scenario cache or the canon.
  The $9 to $14 per-case cost lives in four places; `tests/test_graph.py`
  holds them together.
- Retailer names shown on the page go through `pipeline/labels.py`
  (`public_result`); an unmapped retailer must raise, not ship.
- Never commit in the shared checkout; work in a worktree beside it.
