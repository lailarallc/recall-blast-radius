# HANDOFF — recall-blast-radius

## 2026-12-16 (/improve batch)

**Branch:** `claude/improve-2026-12-16`, worktree `C:/Users/mssha/projects/published/recall-blast-radius-improve-2026-12-16`. Local commits only: not pushed, not merged. Merging to main deploys the API to Fly (fly-deploy.yml runs on every push to main).

**Did:** escaped LIKE wildcards in `/api/lots`; named the $9/$14 cost constants in `pipeline/graph.py` with a test that holds all four copies together; psycopg2-binary 2.9.10 in requirements.txt; client-mode.yml text says v0.2.2 and org-level secret; added CLAUDE.md; README structure; PLAN Open Questions. ce-code-review: 0 findings at P0-P2; one P3 (agreed by 3 reviewers) fixed. Tests 36 -> 38 pass; CI client-mode 5 pass; drift gate clean.

**Needs you:**
1. CORS `*` plus unused `/api/trace` and `/api/lots` (the page only calls `/api/scenarios`). Each opens a fresh connection to cinderhaven-db per request. Recommend: remove both endpoints, or restrict CORS to recall.lailarallc.com and the pages.dev origins. Left as is.
2. Old recall DB password in git history (commits cbc500f `api/db.py`, e0b0041 `pipeline/build_cache.py`, June 2026); not in HEAD; rotated 2026-07-18. Recommend: leave history alone. Left as is.
3. Merge `claude/improve-2026-12-16`: it triggers a Fly deploy (no API behavior change except /api/lots escaping).

**Others' worktrees left alone:** `recall-blast-radius-mobile-tables` (fix/mobile-tables-stack), `recall-blast-radius-pa-fixes` (fix/recall-cost-sourcing); empty folder `recall-blast-radius-wrap`. The shared checkout is on main, 8 commits behind origin/main.

**Next:** owner rulings on the Needs you list. Next /improve 2027-01-13.

## 2026-12-07 16:47 (wrap): Prompt B wording and display fixes

**Started from:** Prompt B, job 5: diagram labels too small on a narrow screen.

**Did:** PR #3 (`pb/narrow-375`). The trace graph is drawn 800 units wide and scaled down, so labels were 5.3px at 375 and about 8px at 1440. Labels are now 12px at every width, with placement right, left or below each node to stay in bounds and clear of each other (`frontend/src/graph.js` only).

**State:** PR #3 open, not merged; pytest 35 pass; CI client-mode, drift x2 pass. No file overlap with PR #2 (`fix/recall-cost-sourcing`).

**Next:** Owner merges PR #3. Remove worktree `recall-blast-radius-pb-375` after merge.

## 2026-12-02 20:22 (wrap)

**Started from:** Scenario C was a label run that reached all 50 SKUs, which no label run could do.

**Did:** Replaced it with the bottle-cap lot (D-019), deployed the API, the page and the website's FSMA 204 line, and changed the database after a verified backup. Separate request: asked to retire the old launch figures. Another session had already done it (platform 6a10550, website c008f7d). Checked that work and changed nothing: the drift gate blocks each requested form, and 187 live pages plus 13 scripts print none of them.

**State:** Live page, API and database agree. Scenario C: 5,417 cases in channel, 20,623 sold, $48,753 to $75,838. Last Fly deploy (64e9c4b) succeeded. The shared checkout `published/recall-blast-radius` was 6 commits behind main before this wrap and was left alone. Branch `u19-bootstrap` belongs to another session.

**Next:** Nothing open here. Accepted as is by the owner (2026-12-02), do not ask again: the phone comparison table cuts off its last column by 18px until scrolled; Scenario A says "1 lots / 1 SKUs"; a 5oz bottle is unusual for marinara and salsa.

---

## 2026-12-02: Scenario C is a bottle-cap lot

**Did:** replaced Scenario C (D-019), dropped shipments after the data end, relabelled retailers, reworded the FSMA 204 date. The figures in the 2026-06-10 entry below are superseded.

**Database step: done.** The refused login reported earlier was a session mistake: `data/profiles.yml` reads its password from the `DBT_PASSWORD` variable, and the script sent that text as the password. The login in the local `.env` works. The D-019 rows were applied in one transaction after a verified backup, and the two derived tables were rebuilt with the dbt models' SQL (dbt is not installed on this machine). Live `/api/trace` checked: the cap lot gives the published Scenario C; both label lots return 404.
**Backup:** `C:/Users/mssha/projects/published/_backups/recall-scenario-c-2026-12-02` (local only, 8 tables).
**Next:** nothing open.

---

## 2026-07-18 22:30 (wrap)

**Started from:** recall live (Phase 7 done). Session opened as a 2-change scenario-viz request; grew into a security incident + full schema migration.

**Did:** (1) Graph containment (viewBox + zoom-to-fit + collision + label culling) + persistent A/B/C comparison strip, verified in-browser (`ea30831`). (2) Security: removed the (dead, already-rotated) recall DB password from source — env-only config, no fallback (`1ef7c20`, `0c0aad8`); full-history scan clean; rotated recall role; recovered cinderhaven-db superuser via in-machine trust socket. (3) Schema migration Option A: aligned standalone `raw` stubs to platform naming `sku_id→sku` / `sku_name→product_name` / `retailer_name→name` across DDL/seeds/generator/queries/dbt (`e1549de`); drop+recreate reseed of `recall_blast_radius.{raw,genealogy}`, `dbt run`+`test` (52 pass), cache regen (`cafa926`); deployed + verified live.

**State:** Deployed & verified — `/health`, `/api/scenarios`, `/api/lots`, packaging-lot `/api/trace` all 200; figures match canonical (50 SKUs / 6 retailers). Tree clean, all code pushed. Parked (do not touch without go-ahead): cinderhaven-db's own `pg`-check/monitor credential state. Local `data/profiles.yml` on proxy port 15432 (gitignored).

**Next:** Nothing open on recall itself. If cinderhaven-db's app `pg` check is still critical, that's the narrower flex monitor/exporter issue — explicit go-ahead required before touching cinderhaven-db secrets/roles.

---

## 2026-06-18 (wrap)

**Started from:** Phase 7 done (portfolio card committed, lailara-website not yet pushed). recall.lailarallc.com live, UI review not yet run.

**Did:** Ran ui-review-skill against recall.lailarallc.com. Found 2 CSS overflow fails (`.hook-stat`, `.scope-headline` — Playfair Display 64px/36px with `line-height: 1`). Fixed both, redeployed. Found third fail (`.margin-math__value`, same root cause). Fixed, redeployed. Final: 11 passed, 0 failed, 1 warning (dbt artifact noise). Committed `42389b9`.

**State:** recall.lailarallc.com fully live, UI review clean. API on Fly ✅. lailara-website card committed and pushed — needs redeploy to appear on lailarallc.com/work. 1 review.yaml noise warning (dbt artifact `data/target/**` not excluded).

**Next:** Deploy lailara-website and verify card live at lailarallc.com/work. Then LinkedIn post with Scenario B screen capture (47× blast radius). Optional: add `data/target/**` to review.yaml exclude list.

---

## 2026-06-11 16:15 (wrap)

**Started from:** Phase 6 wrapped and deployed. Phase 7 next: portfolio card on /work.

**Did:** Added "The Blast Radius — Recall Traceability" engagement card to lailara-website `/work/page.tsx` (`engagements` array, `external: true` → recall.lailarallc.com). Added cross-link paragraph to `fsma-204/page.tsx` "Where brands actually fail" section (47× figure, same inline link pattern as Product Data Health Audit). Committed to lailara-website (`c3b833b`).

**State:** Card committed locally in lailara-website, not yet pushed. recall.lailarallc.com SSL still pending. lailara-website 19 commits ahead of origin.

**Next:** Push lailara-website and verify card live at lailarallc.com/work. Verify recall.lailarallc.com active (`curl -I https://recall.lailarallc.com`).

---

## 2026-06-11 16:00

**What changed:** Phase 7 portfolio card added to lailara-website + FSMA 204 cross-link

**Why:** Phase 7 deliverable — "Risk & Traceability" engagement card on /work page links to recall.lailarallc.com; FSMA 204 pillar page now references the 47× Scenario B figure in "Where brands actually fail."

**State:** Card committed to lailara-website (c3b833b), not yet pushed/deployed. recall.lailarallc.com SSL still pending verification.

**Next:** Push lailara-website and verify card live at lailarallc.com/work.

---

## 2026-06-11 15:30 (wrap)

**Started from:** `fly deploy` blocked — `psycopg2-binary==2.9.9` has no Python 3.13 wheel, failing at pip install in Docker.

**Did:** Fixed psycopg2 version (2.9.9→2.9.10, has cp313 manylinux wheel). Deployed FastAPI to Fly.io. Fixed `API_BASE` (was dead Vite env var pattern — replaced with hostname detection). Deployed frontend to Cloudflare Pages. Added `recall.lailarallc.com` custom domain + CNAME via Cloudflare API. Pushed to GitHub.

**State:** API live at `https://recall-blast-radius.fly.dev/api/scenarios` ✅. Frontend live at `https://recall-blast-radius.pages.dev` ✅. `recall.lailarallc.com` CNAME set, SSL cert pending ⏳. Dagster asset integration not done. Known data bug: `cases_sold_through > cases_in_channel` (display-clamped, dbt not fixed).

**Next:** Verify `recall.lailarallc.com` active (`curl -I https://recall.lailarallc.com`). Then Phase 7: portfolio engagement card.

---

## 2026-06-10 22:00 (wrap)

**Started from:** Phase 4 code written but untested; `build_cache.py` just written; Phase 5 not started.

**Did:** Verified Phase 4 end-to-end (fixed scope panel path bug, AbortController timeout, soldPct clamp); ran cache builder against Fly proxy; started API + frontend servers; verified all 3 scenarios. Wrote Phase 5: Scenario B narrative, margin math ($52K–$81K vs $10M+ vs ~$2.75M EBITDA), FSMA 204 KDE/CTE table, 10-question checklist.

**State:** Phases 0–5 complete and committed. Frontend fully functional. Known bug: sold-through > in-channel in scope model (spawn task queued).

**Next:** Phase 6 — write Dockerfile, `fly deploy` FastAPI, `wrangler pages deploy` frontend, configure `recall.lailarallc.com`. Check Fly env vars (`DATABASE_URL` with scoped role).

---

## 2026-06-10 21:30

**What changed:** Phases 4 and 5 complete — D3 blast-radius graph, full narrative layer, FSMA 204 table, readiness checklist

**Why:** Session continued from compacted context; built out the complete frontend (graph → scope panel → narrative → evidence), verified all three scenarios live against the API, and committed both phases.

**State:** Phases 0–5 done and committed. Frontend fully functional: D3 force graph (depth-layered, arrowheads, click-to-pin), scope panel (cases/lots/cost/retailers), scenario B narrative (47× blast radius), margin math panel, FSMA 204 KDE/CTE table (17 elements), 10-question checklist. Known bug: `cases_sold_through` > `cases_in_channel` in scope model (clamped in display; spawn task queued).

**Next:** Phase 6 — `fly deploy` FastAPI to Fly.io, `wrangler pages deploy` frontend to Cloudflare, point `recall.lailarallc.com` subdomain.

## 2026-06-10 (Phase 4 complete)

**Started from:** Phases 0-3 done. Phase 4 (D3 visualization) was next.

**Did:** Complete Phase 4 frontend implementation:
- `frontend/src/graph.js` — full rewrite: depth-based Y force layering (ingredient→batch→fg_lot→shipment→retailer top-to-bottom), arrow-head directed edges (pre-shortened line endpoints), node sizing by type (ingredient/packaging 14px, retailer 12px, batch/fg_lot 10px, shipment 7px), click-to-pin with 200ms D3 opacity transition + dark callout card, node type legend
- `frontend/src/app.js` — full rewrite: scenario cache (single fetch), renderScenarioMeta (title + description below switcher), full scope panel (cases_in_channel, cases_sold_through + %, lots, SKUs, cost range, notification_list), `.graph-error` state for API-down
- `frontend/src/styles.css` — expanded (external pass added hook/loading/error classes, sticky scope panel, overflow:hidden on graph container)

**State:** Phase 4 complete and verified. All 3 scenarios render against live API (Fly proxy + uvicorn + `pipeline/cache/scenario_graphs.json`). Scenario A: 9 nodes, 121 cases. Scenario B: 53 nodes, 5,785 cases, 6 retailers to notify. Scenario C: 443 nodes (aggregated), 54,576 cases, $491K–$764K cost. Scope panel, legend, click-to-pin all working.

**Known data issue:** `cases_sold_through` > `cases_in_channel` in `fct_blast_radius_scope` estimate logic — display clamped to 100%; underlying dbt model bug to fix separately.

**To start dev:** `flyctl proxy 5432 -a cinderhaven-db` → `python -m uvicorn api.main:app --reload` → `python -m http.server 3000 --directory frontend`

**Next:** Phase 6 — Fly.io FastAPI deploy + Cloudflare Pages frontend + recall.lailarallc.com subdomain.

---

## 2026-06-10 (Phase 5 complete)

**Did:** Full narrative and evidence layer — Scenario B gut-punch copy (47× blast radius from one shared lot), margin math ($52K–$81K retrieval vs $10M+ industry average vs ~$2.75M Cinderhaven EBITDA), FSMA 204 KDE/CTE mapping table (Receiving/Transformation/Shipping, 17 KDEs, 2 "Planned" gaps: BOL reference docs), 10-question traceability readiness checklist. All verified in preview.

**State:** Phases 0–5 complete. Frontend is fully functional (API + D3 graph + narrative). Ready for deployment.

**To start dev:** `flyctl proxy 5432 -a cinderhaven-db` → `python -m uvicorn api.main:app --reload` → `python -m http.server 3000 --directory frontend`

---

## 2026-06-10 18:30

**Started from:** Brand new project. Only `brief_recall_blast_radius.md` existed.

**Did:** Full scaffold + Phase 0 deep-research (96-agent, 14 confirmed claims) + Phase 1 genealogy schema — DDL, recursive CTE, seed generator (seed=400), dbt staging + mart models, dbt sources.yml tests, Dagster loader asset.

**State:** All Phase 1 files written, nothing run. Two known bugs: O(n²) BOM lookup in generate_genealogy.py; missing parent_id in fct_blast_radius. Not a git repo yet.

**Next:** Fix O(n²) BOM lookup + add parent_id → run end-to-end (docker compose → DDL → generate_genealogy.py → dbt run && dbt test) → register seed=400 in CINDERHAVEN_CANONICAL.md → then Phase 2 (FastAPI /trace endpoint).

---

**Session:** 2026-06-10 (Phase 0 research + Phase 1 schema)
**Phase:** 1 — Genealogy data model (mostly done; 2 tasks remain)
**Status:** Schema complete. Not yet run end-to-end.

---

## What was done this session

### Phase 0 research (complete)
- FSMA 204 date confirmed: **July 20, 2028** (FR Doc. 2025-14967 + Continuing Appropriations Act of 2026)
- Cinderhaven SKUs NOT on FTL (hot sauce / spice blends are shelf-stable); upstream nuance documented
- Walmart: all-food mandate, Aug 1 2025 (past); Kroger: all-food GS1 mandate (past)
- Recall cost: $10M+ (2010 Deloitte/GMA/FMI) — NOT the GMA 2011 whitepaper (common misattribution)
- All findings in DECISIONS.md (D-001 through D-008)

### Phase 1 data model (mostly complete)
Written but NOT run:
- `data/schema/genealogy_ddl.sql` — full DDL: co_packers, ingredients, ingredient_lots, production_batches, batch_ingredient_map, fg_lots, packaging_lots, batch_packaging_map, shipment_lot_map, scenarios + indexes
- `data/schema/trace_forward.sql` — recursive CTE (ingredient_lot → batch → fg_lot → shipment → retailer)
- `pipeline/generate_genealogy.py` — seed generator (seed=400); produces ~1,200 ingredient lots, ~600 batches, ~600 FG lots, ~2,400 shipment links, 3 preset scenarios
- `data/models/staging/` — stg_ingredient_lots, stg_production_batches, stg_fg_lots
- `data/models/genealogy/` — fct_blast_radius (recursive CTE mart), fct_blast_radius_scope (cost model)
- `data/models/sources.yml` — all sources with full dbt test coverage
- `pipeline/assets.py` — Dagster genealogy_seed asset (full Postgres loader)

## What doesn't work yet

End-to-end not run. Likely issues to find:
1. `generate_genealogy.py` BOM loop has a list comprehension lookup that's O(n²) — should be refactored to a dict lookup before running on full dataset
2. `fct_blast_radius` recursive CTE in dbt will be slow without pg_recursion depth guard; add `MAXRECURSION` config or depth limit
3. `dbt_project.yml` needs sources.yml location reference (`source-paths` or model-paths covers it)
4. The `genealogy_graph` Dagster asset needs parent_id stored in fct_blast_radius to build proper NetworkX edges

## What's next

**Immediate (finish Phase 1):**
1. Fix the O(n²) BOM lookup in generate_genealogy.py (pre-index ing_lot_pool by date)
2. Run: `docker compose up -d db && python pipeline/generate_genealogy.py` to verify counts
3. Run: `dbt run && dbt test` to verify models and tests pass
4. Register seed=400 in cinderhaven-data-platform/CINDERHAVEN_CANONICAL.md

**Then Phase 2 (graph construction):**
- Add parent_id to fct_blast_radius for NetworkX edge building
- Implement the NetworkX graph in genealogy_graph asset
- Wire up the /trace FastAPI endpoint against fct_blast_radius

## Key files

| File | Purpose |
|------|---------|
| `DECISIONS.md` | All research findings (D-001 to D-008) — cite these in the piece |
| `data/schema/genealogy_ddl.sql` | DDL — run this first against fresh Postgres |
| `pipeline/generate_genealogy.py` | Seed generator (seed=400) |
| `data/schema/trace_forward.sql` | The recursive CTE — the core query |
| `data/models/genealogy/fct_blast_radius.sql` | dbt-ified version of above |
| `data/models/genealogy/fct_blast_radius_scope.sql` | Scope panel data (cost model) |
| `pipeline/assets.py` | Dagster asset: genealogy_seed loads everything |

## Cost model (in fct_blast_radius_scope)
Direct cost per in-channel case: $9–$14 (disposal $4 + freight $1.50 + retailer fees $2.50 + admin $1)
This is the number that feeds the margin math in the piece.

## 2026-12-17 19:11

**What changed:** `pipeline/` (assets, build_cache, seed) now load secrets from this repo's gitignored `.env` (PR #12).

**Why:** Secrets come from the repo's own `.env`, never from Windows variables (global CLAUDE.md, 2026-12-17). CI and live apps keep their own secrets.

**State:** This repo uses its own database login, so today's superuser rotation did not touch it; one script was proven to connect from `.env` alone.

**Next:** Nothing open from this change.

---

## 2026-12-17 23:03

**What changed:** prod_guard re-vendored to the current fleet-ops master (sha256 d0e34af6431a), PR #14.

**Why:** The old copy misread some connection forms, so a target pointing at a production tunnel could pass.

**State:** The copy matches the master byte for byte; CI on main is green. No other file changed.

**Next:** Nothing open from this change.

---

## 2026-12-20 10:44

**What changed:** Fly deploys wait for the full test suite, and setup-flyctl is pinned to 1.6

**Why:** A failing test could still reach the live app, and the deploy tool was an unpinned master (NEEDS-YOU #144).

**State:** Workflow files only. test_demo_golden.py needs the private lailara_engagement library, so it is not in the gate and runs in no workflow yet.

**Next:** Run test_demo_golden.py in client-mode.yml, which already has the library.

---

## 2026-12-20 15:03

**What changed:** README quick start no longer uses Docker

**Why:** Owner's order. The preset scenarios need no database (`build_cache.py --from-seed`); tracing any other lot uses a native PostgreSQL on port 55441.

**State:** Both routes were run end to end; their scenario caches hold the same content. The old step `python pipeline/seed.py` failed on import, so the README now says `python -m pipeline.seed`. No code changed; `docker-compose.yml` is still here, unused by the README.

**Next:** Nothing open from this change.

---

## 2026-12-20 15:40

**What changed:** The API serves only /api/scenarios, and CORS allows only the site (PR #18, 93b6f74).

**Why:** /api/trace and /api/lots were unused by the page but live, and each call opened a cinderhaven-db connection (OPEN-ITEMS #31, D-023).

**State:** Live: /health and /api/scenarios 200, /api/trace and /api/lots 404, CORS echoes recall.lailarallc.com and no other origin. Page draws the graph at 375 and 1440 with no console errors. The Fly app still holds a DATABASE_URL secret it no longer reads.

**Next:** Remove the unused DATABASE_URL secret from the Fly app when convenient.

---

## 2026-12-20 16:05

**What changed:** Removed the unused DATABASE_URL secret from the Fly app recall-blast-radius.

**Why:** Since PR #18 the API reads only the scenario cache; the API imports nothing from pipeline/.

**State:** The app holds no secrets. After the redeploy, /health and /api/scenarios return 200.

**Next:** Nothing open.

---

## 2026-12-21 12:24

**What changed:** python-dotenv 1.0.1 to 1.2.2, pytest 8.4.2 to 9.0.3; `permissions: contents: read` in every workflow that lacked it.

**Why:** OPEN-ITEMS #74 and #75. Dependabot alerts; the workflows now say how little access their token needs.

**State:** No app code or figure changed. The 2 dagster alerts stay open: a big version jump, and dagster is not in the live app.

**Next:** Nothing open from this change.

---
