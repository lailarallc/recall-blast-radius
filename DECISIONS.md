# DECISIONS — recall-blast-radius

---

## D-023: The API serves only /api/scenarios; CORS allows the site only

**Date:** 2026-12-20. Owner yes (OPEN-ITEMS #31), reversing the D-022 safe default.

- **Removed:** `/api/trace`, `/api/lots` and `api/db.py`. The page calls only `/api/scenarios`, which reads the committed scenario cache, so each removed route only opened a cinderhaven-db connection per call for no visitor.
- **CORS:** `https://recall.lailarallc.com`, any `recall-blast-radius.pages.dev` preview, and `localhost:3000` (the README's local frontend). GET only. Was `*`.
- **Left alone:** the Fly app's `DATABASE_URL` secret, which the API no longer reads. Removing a secret is a separate step.
- **Do not:** add a live tracing route back without a read-only login and a rate limit.

---

## D-022: /improve 2026-12-16 calls (for owner review)

**Date:** 2026-12-16. Made without asking under the batch's no-questions rule; each is reversible.

- **CLAUDE.md created.** The repo had none. Built only from README, DECISIONS and the CI workflows; no new rules invented.
- **Cost constants: named in graph.py, held together by a test, not a single source.** The dbt SQL and client_mode.py cannot import one Python constant cheaply (dbt is SQL; client_mode needs lailara_engagement), so `test_cost_per_case_constants_agree_everywhere` reads all four copies (graph.py, `fct_blast_radius_scope.sql`, client_mode.py, `frontend/index.html`) and fails on drift. No served figure changed.
- **requirements.txt psycopg2-binary 2.9.9 -> 2.9.10.** Version bump of an existing dependency to match requirements-api.txt and the deployed image; nothing installed.
- **Safe default, owner's call:** CORS stays `*` and the unused `/api/trace` and `/api/lots` endpoints stay. Removing them is a scope cut; narrowing CORS could break preview or pages.dev origins after deploy.
- **Safe default, owner's call:** the old recall DB password left in history (2 commits, June 2026; rotated 2026-07-18 per HANDOFF) stays. Rewriting history needs a force push.
- **Not pinned:** `superfly/flyctl-actions/setup-flyctl@master`. It is Fly's documented usage, and a pin changes the deploy path, which only a deploy can verify.

---

## D-021: No outside recall-cost figure; compare only Cinderhaven's modeled costs

**Decision (owner ruling 4, 2026-12-06):** The $10M recall figure and the EBITDA comparison built on it are removed from every surface: page hook, margin math, sources footnote, LinkedIn draft and brief. The page now compares only Cinderhaven's own modeled direct cost. The hook shows Scenario C, $48,753 to $75,838 (5,417 cases in channel at $9 to $14 per case; `pipeline/cache/scenario_graphs.json`, scenario C `cost_low`/`cost_high`, the same figures the scope panel shows rounded as "Est. direct cost"). The margin math sets Scenario B ($52,065 to $80,990) against Scenario C ($48,753 to $75,838), both as "est. direct cost".
**Why (owner):** nobody could open the Deloitte report, the figure is from 2009, and it describes far larger companies than Cinderhaven. With it gone, the ~$3.7M EBITDA estimate and the assumed 11% margin had nothing to compare against, so they went too (canon files untouched).
**Kept:** the FDA and eCFR citations, the conditionals rewritten under D-020, and the D-015 line-height fix.
**Session call for owner review:** the margin math shows Scenario B in full dollars ($52,065 to $80,990, was "$52K to $81K") so both columns read the same way; checklist 07 and the scope panel still round to thousands.
**Supersedes:** D-020 and D-004.
**Do not:** put an industry or outside recall-cost figure, or an EBITDA or "years of earnings" comparison, on any served surface or draft. `tests/test_scenario_c.py::test_no_outside_recall_cost_comparison` checks the page, app.js, README and the scenario cache.

---

## D-020: The recall cost is a sourced 2009 average, not a "$10M+" floor

**Superseded by D-021 (owner, 2026-12-06): the $10M figure and the EBITDA comparison are removed.**

**Decision (session call for owner review, 2026-12-06):** The page shows "$10M", not "$10M+", as "the average cost of a recall ... in addition to brand damage and lost sales" reported by 54 large companies in Deloitte's May 2010 "Recall Execution Effectiveness" report for GMA, FMI and GS1 US (late-2009 survey). Cited as reported by Reliable Media (reliamag.com, updated 2026-11-02), opened 2026-12-06, because the Deloitte PDF could not be opened (the GS1 India copy returns 404; the Wayback Machine refused automated fetches).
**Why:** The source states an average, not a floor, and says nothing about attorney fees or a cost breakdown, so "$10M+", "conservative floor", "before attorney fees" and "retrieval + logistics + testing + legal + PR + shelf recovery" went. The EBITDA comparison stays (10 / 3.66 = 2.7 years; 11% x $33.2M TTM is from canon) but now says it compares a large-company 2009 average, not "a full recall" at Cinderhaven.
**Not the source:** "Recall: The Food Industry's Biggest Threat to Profitability" is a 2012 sponsored white paper by Tyco Integrated Security in Food Safety Magazine that repeats the figure as "direct costs" from an unnamed FMI/GMA study. GMA's October 2011 "Capturing Recall Costs" survey gives no average (per Advisen, June 2016: 52% of affected respondents put the impact above $10 million).
**Also:** every other outside-world claim on the page now cites a source opened 2026-12-06 (FDA FSMA 204 page, FR Doc. 2025-14967, 21 CFR Part 1 Subpart S, FDA Food Traceability List). Unsourced "most brands" generalizations were rewritten as conditionals.
**Supersedes:** D-004.
**Do not:** show the recall figure as "$10M+" or a floor, call it "direct costs", or put it beside Cinderhaven figures without saying it is a 2009 large-company average, on any served surface: page hook, hook label, margin math, checklist 07, footnotes, README. Still carrying the old "$10M+" wording, left for the owner: `drafts/linkedin-post-draft.md` and `brief_recall_blast_radius.md` (neither is served).

---

## D-019: Scenario C is a bottle-cap lot, not a label run

**Decision (owner, 2026-12-02):** Scenario C is one lot of bottle caps (`PKG-CAP-250602-001`) on all 10 Artisan Sauces. A jar-lid version was built first; the owner replaced it. Cinderhaven buys the caps and supplies both co-packers; the page says so. Both label lots are removed.
**Why:** Labels are printed per SKU, so one label run cannot reach 50 SKUs. The sauces keep the 5oz bottle already listed (ING-030).
**Window rule:** every Artisan Sauce batch from receipt (2025-06-02) to the end of the data. Session calls for review: 500,000 caps bought against 489,624 used, and the supplier name (Cascade Packaging Group, from the platform's `SUP-PKG-01`).
**Data end (owner, 2026-12-02):** the generator records no shipment dated after 2026-01-02. Three were dropped: one in Scenario C (58 cases in channel) and two outside every scenario.
**Also:** retailers are served under the fleet labels (`reference/retailer_display_labels.json`), because the page shows dollar figures beside them. The seed and database keep real names. `build_cache.py --from-seed` rebuilds the cache with no database; a test holds the committed cache to it.
**Supersedes in part:** D-001 and D-009 wording. July 20, 2028 is the earliest FDA may enforce, set by Congress. Never call it the compliance deadline; FDA's proposal is not final.
**Do not:** apply one packaging lot to SKUs that could not share it.

---

## D-018 — recall stays standalone `raw` stubs; do NOT migrate to platform `cinderhaven.raw`

**Decision:** recall creates and queries its own `raw` stub schema (`product_master`, `retailers`, `shipments`) in its own `recall_blast_radius` database. Do not repoint it at the platform's canonical `raw`.

**Date:** 2026-07-18

**Why:** The platform `raw` lives in a *separate* `cinderhaven` database on the same cluster — cross-database FKs are impossible, `public_marts` doesn't exist, and recall models retailers only (no distributors/sku_costs). "Aligning to the platform" means matching column *names* (Option A), not consuming platform tables (Option B, which is architecturally infeasible without postgres_fdw or moving schemas).

**Scope:** Any future "sync recall to the platform" request.

**Do not:** Attempt to drop the stubs and read `cinderhaven.raw` directly, or add cross-database FKs.

---

## D-017 — Local proxy to cinderhaven-db uses a non-5432 port + explicit 127.0.0.1

**Decision:** When proxying to cinderhaven-db for local recall work, use a dedicated local port (e.g. `fly proxy 15432:5432 -a cinderhaven-db`) and connect to `127.0.0.1:15432` — never `localhost:5432`.

**Date:** 2026-07-18

**Why:** A local Postgres squats `127.0.0.1:5432` (and `::1:5432`) on Shawn's machine; `localhost` resolves to `::1`. Using `localhost:5432` silently connects to the wrong DB and produces confusing auth failures. Verified 2026-07-18.

**Scope:** All local recall pipeline/dbt/seed work against cinderhaven-db.

**Do not:** Use `localhost` or port 5432 for the proxy; don't assume an auth failure means the credential is wrong before checking you're hitting the proxy, not the local Postgres.

---

## D-016 — DB connection config is env-only; no hardcoded credential fallback

**Decision:** `get_conn()` reads `DATABASE_URL` from the environment and raises if unset. No connection string with real credentials is ever a code default.

**Date:** 2026-07-18

**Why:** The repo is public. A hardcoded fallback `DATABASE_URL` leaked the `recall_blast_radius_app` password into source and git history. Env-only prevents recurrence.

**Scope:** `api/db.py`, `pipeline/build_cache.py`, `pipeline/seed.py`, `pipeline/assets.py`, and any new DB-touching module.

**Do not:** Add a `os.environ.get("DATABASE_URL", "postgresql://…real creds…")` fallback, or commit `.env` / `data/profiles.yml` (both gitignored).

---

## D-015 — Playfair Display minimum line-height for display-size numbers

**Decision:** Set `line-height: 1.1` (minimum) on any Playfair Display element above 20px. Never use `line-height: 1` on large serif text.

**Date:** 2026-06-18

**Why:** Playfair Display's cap-height and descender metrics are taller than web-safe serif fallbacks. `line-height: 1` clips the glyph box at display sizes — confirmed at 64px (4px clip), 36px (2px clip), and 28px (2px clip) in production on recall.lailarallc.com.

**Scope:** All Lailara portfolio pieces and deliverables using Playfair Display for headings, headline numbers, chart titles, or any text above 20px.

**Update (session call for owner review, 2026-12-06):** 1.1 was not enough for numbers that start with "$": the UI review measured the glyph 7px past the box at 64px and 2px to 3px past it at 28px and 36px. Now `.hook-stat` 1.3, `.scope-headline` and `.margin-math__value` 1.25. Measure with the UI review; do not assume 1.1 holds.

**Do not:** Use `line-height: 1` on any Playfair Display element intended to display cleanly in a browser or PDF. For body text (14–17px), the standard `line-height: 1.5–1.6` already covers this.

---

## D-014 — lailara-website repo location for portfolio work

**Decision:** The lailara-website Next.js source is at `C:\Users\mssha\projects\reference\lailara-website\site`. Use `gh repo list MsShawnP` to locate any repo, not filesystem search.

**Date:** 2026-06-11

**Why:** Repo lives in `reference/`, not `active/` or `published/`. Filesystem searches iterated through all three before finding it.

**Scope:** Any session that touches the main website (portfolio cards, pillar pages, nav, global layout).

**Do not:** Search with `find` or `glob` for the website source — use `gh repo list` then check `reference/lailara-website/site`.

---

## D-001 — FSMA 204 compliance date to cite in the piece
**Decision:** July 20, 2028  
**Date:** 2026-06-10  
**Rationale:** Original date (January 20, 2026) was extended by FDA via proposed rule FR Doc. 2025-14967 (August 7, 2025). Congress independently locked in July 20, 2028 as the non-enforcement date via the Continuing Appropriations Act of 2026 (November 2025). Operationally binding. **Primary source:** federalregister.gov/documents/2025/08/07/2025-14967

---

## D-002 — Cinderhaven SKU FTL coverage
**Decision:** Hot sauces and dry spice blends are NOT on the FDA Food Traceability List. Do not describe them as FSMA 204-covered finished goods.  
**Credibility marker to use:** Acknowledge the upstream nuance — if FTL-listed raw ingredients (fresh peppers, leafy greens) enter the co-packer's supply chain, partial traceability obligations attach to *that upstream step*, not to the finished shelf-stable SKU. This is the detail that signals someone who read the rule.  
**Date:** 2026-06-10

---

## D-003 — Retailer mandate framing
**Decision:** Cite Walmart (August 1, 2025, all food suppliers) and Kroger (GS1-standard, all food products entering facilities) as already past their internal deadlines — independent of the FDA extension. The regulatory clock is largely theater; the channel pressure is live.  
**Source quality:** Walmart — primary (Walmart food safety supplier portal). Kroger — secondary (Food Safety Magazine). Do not cite a specific Kroger date without better sourcing.  
**Date:** 2026-06-10

---

## D-004 — Recall cost figure and attribution
**Superseded by D-020, then D-021 (no outside recall-cost figure).**  
**Decision:** Use "$10M+ in direct costs" framed as a conservative floor. Correct attribution: 2010 Deloitte Consulting study commissioned by GMA and FMI (54 companies, $481B combined sales). Do NOT attribute to the GMA 2011 whitepaper — that document contains no $10M average; the attribution in secondary literature is a misattribution.  
**Qualifier to include:** "2010 Deloitte/GMA/FMI; Consumer Brands Association data suggests >50% of companies now exceed this, making it a floor."  
**Date:** 2026-06-10

---

## D-005 — Genealogy seed number
**Decision:** seed=400  
**Rationale:** Existing seeds — 42 (main platform), 200 (distressed scenario), 300 (defect profile). Next available. Must be registered in CINDERHAVEN_CANONICAL.md in cinderhaven-data-platform.  
**Date:** 2026-06-10

---

## D-006 — Trace direction in v1
**Decision:** Trace-forward only (ingredient lot → … → stores/retailers)  
**Rationale:** Trace-back (ingredient sourcing upstream from suppliers) adds co-packer supplier relationship complexity with no narrative payoff in the recall scenario. All three preset scenarios run forward. Trace-back is a natural v2 addition.  
**Date:** 2026-06-10

---

## D-007 — Preset scenarios vs. free lot picker
**Decision:** Both. Three preset scenarios for the narrative arc; free lot picker for any lot_id in the data.  
**Rationale:** The "data integrity work" concern in the brief is resolved by the seed being fully consistent — if every lot has valid genealogy, any lot_id is queryable. Presets are hardcoded for the story; the picker lets a reader explore.  
**Date:** 2026-06-10

---

## D-009 — Cite the Continuing Appropriations Act as primary FSMA 204 date authority
**Decision:** When citing the July 20, 2028 FSMA 204 date, the Continuing Appropriations Act of 2026 (November 2025) is the load-bearing citation — not FR Doc. 2025-14967 alone.  
**Why:** FR Doc. 2025-14967 is a *proposed* rule, not a final rule. A food-industry reader who notices the "proposed" status could dismiss the piece's regulatory framing. Congress's appropriations act independently mandates the same non-enforcement date and is not subject to the proposed/final caveat.  
**Scope:** Any page, copy, or client deliverable citing the FSMA 204 compliance date.  
**Do not:** Cite FR Doc. 2025-14967 as the sole authority. Always pair it with the Continuing Appropriations Act of 2026, or lead with the Congressional citation.  
**Date:** 2026-06-10

---

## D-010 — Commit scenario cache to the repo

**Decision:** `pipeline/cache/scenario_graphs.json` is committed to git alongside the source code.

**Date:** 2026-06-10

**Why:** The `/scenarios` endpoint reads from this file at serve time. Without it in the repo, deploying the API requires running `build_cache.py` against the live database as a post-deploy step — adding a Fly proxy dependency to the deploy pipeline. Committing the cache means the API serves scenarios on boot, with no DB required for that endpoint.

**Scope:** This repo only. The cache is generated data, but the deploy-time tradeoff favors committing it.

**Do not:** Commit the cache after a seed change without verifying the scenario graphs still match the narrative copy (case counts, retailer lists, cost figures are cited in index.html).

---

## D-011 — Use `python -m uvicorn` not bare `uvicorn` on this machine

**Decision:** All launch configs and scripts that start uvicorn use `python -m uvicorn`, not `uvicorn` as a standalone executable.

**Date:** 2026-06-10

**Why:** On Windows Store Python, uvicorn's script entry point is not on the system PATH. `uvicorn` as a command produces `ENOENT`; `python -m uvicorn` works because Python itself is on PATH.

**Scope:** `.claude/launch.json`, any Makefile or run script added to this repo, deployment documentation.

**Do not:** Use bare `uvicorn` as a command in any config file in this project.

---

## D-012 — Use preview_snapshot over preview_screenshot for page verification

**Decision:** `preview_snapshot` (accessibility tree) is the primary tool for verifying page content in this project. `preview_screenshot` is unreliable with D3 SVG pages.

**Date:** 2026-06-10

**Why:** D3 force simulations and/or the headless browser renderer cause `preview_screenshot` to time out consistently (30s). `preview_snapshot` returns the full DOM text tree instantly and is sufficient to verify labels, structure, and data values. Use `preview_eval` for computed values or JS state.

**Scope:** All frontend verification in this project during development.

---

## D-013 — Use Cloudflare REST API (not wrangler) for Pages custom domains

**Decision:** Add custom domains to Cloudflare Pages projects via the REST API, not wrangler CLI. Create the CNAME DNS record explicitly as a second call.

**Date:** 2026-06-11

**Why:** `wrangler pages domain add` does not exist in wrangler v4. The REST API works reliably with `CLOUDFLARE_API_TOKEN` already in the environment.

**Scope:** All Lailara Cloudflare Pages projects needing a custom subdomain.

**Do not:** Attempt `wrangler pages domain *` — the subcommand doesn't exist. Also: CNAME is not auto-provisioned by the Pages domain-add API call even on same-account zones — always create it explicitly via `POST /zones/{zone_id}/dns_records` with `"proxied": true`.

**Endpoints:**
- Add domain: `POST /accounts/{account_id}/pages/projects/{name}/domains` `{"name":"sub.lailarallc.com"}`
- Add CNAME: `POST /zones/{zone_id}/dns_records` `{"type":"CNAME","name":"sub","content":"{name}.pages.dev","proxied":true,"ttl":1}`

---

## D-008 — Genealogy schema placement
**Decision:** Standalone Postgres in this repo (docker-compose). Includes stub platform tables (product_master, retailers, shipments) seeded from canonical values, plus new `genealogy` schema tables.  
**Rationale:** Portfolio piece must run standalone without a live connection to cinderhaven-data-platform on Fly.io. SKU IDs and retailer IDs are canonical-conformant (50 SKUs, 6 retailers) so downstream reconciliation is possible if integrated later.  
**Date:** 2026-06-10
