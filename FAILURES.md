# FAILURES — recall-blast-radius

Approaches that didn't work and why. Read before repeating.

---

## 2026-12-16: Reverting a mutation test also reverted a real edit

**What failed:** To prove the new cost test fails on drift, `client_mode.py` was changed by sed and put back with `git checkout client_mode.py`. That also threw away the uncommitted comment fix in the same file.

**Why:** `git checkout <file>` restores the index copy, not the copy before the mutation.

**Fix:** Commit (or stash) real edits before a mutation test, or undo the mutation with the inverse edit. The lost comment was re-applied before commit.

**Tags:** git, testing

---

## 2026-12-02: A seed change was deployed while the owner was changing their mind

**What failed:** The jar-lid Scenario C was merged and deployed on a paste that began "signed". The owner then sent "stop" and "Not signed". Cancelling the website deploy came too late, so the unwanted version was live until the bottle-cap version replaced it.

**Why:** The merge and deploys ran back to back, so there was no point left to stop them.

**Fix:** Check for new owner messages between the merge and each deploy, and say which step runs next.

**Tags:** process, deploy, signature

---

## 2026-12-02: A script error was reported as a refused login

**What failed:** A database script read the password line in `data/profiles.yml` as plain text. That line is a pointer to the `DBT_PASSWORD` variable, so the login failed and was reported as a bad password.

**Why:** The script did not render the dbt template, and the failure was not checked against a second source.

**Fix:** Read the login from the local `.env`. Before reporting a bad password, confirm that the script sent a real value. Never print it.

**Tags:** postgres, dbt, credentials

---

## 2026-12-02: A live check passed over pages it never loaded

**What failed:** One scan of the live site printed no old figures, but every page check had crashed. The output filter also hid the error lines. The sign was "0 js".

**Why:** An edit to the script deleted a variable, and errors were caught and filtered out.

**Fix:** Count the pages that loaded and fail if the count is wrong. Never filter error lines out of a check.

**Tags:** verification, false-clean

---

## 2026-12-02: Deploys did not start during a GitHub outage

**What failed:** Pushes to main started workflows 11 to 24 minutes late, or not at all. Deploys were run by hand.

**Why:** GitHub outage, 11:26 AM to 3:51 PM Eastern (https://stspg.io/1vhl5mtky7g3). Our workflow files were fine.

**Fix:** Check githubstatus.com before looking for a fault in the workflow, then use `gh workflow run <file> --ref main`.

**Tags:** github-actions, deploy

---

## 2026-07-18 — Per-row seed over the Fly proxy is slow and fragile

**What failed:** `pipeline/seed.py` loads ~11k rows as individual `cur.execute` INSERTs inside one transaction. Over the Fly proxy this takes minutes, and the proxy tunnel (and a session teardown) dropped mid-load twice — each time the whole transaction rolled back, leaving the DDL-created tables empty. A `| grep` on the command also masked Python's real non-zero exit code (looked like exit 0).

**Why:** ~11k network round-trips over a flaky tunnel is a long exposure window; single-transaction load is all-or-nothing.

**Fix:** Batched loader — `psycopg2.extras.execute_values`, one round-trip per table (~13 total). Finished in seconds. For pipe commands, check the process's own exit code, not the pipe's.

**Tags:** seed, fly-proxy, reliability, postgres

---

## 2026-07-18 — `localhost:5432` connected to the wrong database

**What failed:** Local pipeline connections via `localhost:5432` hit a local Postgres on the dev machine (`localhost` → `::1`; a local PG also squats `127.0.0.1:5432`) instead of the Fly proxy → cinderhaven-db. Surfaced as `password authentication failed for user "recall_blast_radius_app"` even though the credential was correct.

**Why:** A local Postgres occupies `127.0.0.1:5432`/`::1:5432`; `localhost` resolves to IPv6 first.

**Fix:** Proxy on a dedicated port (`fly proxy 15432:5432`) and connect to `127.0.0.1:15432` explicitly. See D-017.

**Tags:** local-dev, networking, fly-proxy, postgres

---

## 2026-06-11 — Filesystem search for lailara-website repo was slow

**What failed:** Multiple `find` / `glob` / `grep` searches across `projects/active`, `projects/published`, and `projects/reference` to locate the lailara-website source. Took several rounds before finding it at `C:\Users\mssha\projects\reference\lailara-website\site`.

**Why:** The repo lives in `reference/`, not `active/` or `published/`, which isn't the natural search order.

**Fix:** Use `gh repo list MsShawnP` first when looking for any repo — name is instantly visible and avoids filesystem iteration.

**Tags:** workflow, repo-discovery, lailara-website

---

## 2026-06-10 — O(n²) BOM lookup in generate_genealogy.py

**What failed:** The batch loop that finds ingredient lots received before a batch's production date re-indexes the full `records["ingredient_lots"]` list on every iteration via a list comprehension index lookup — O(n²) over ~1,200 lots × ~600 batches = ~720K operations.

**Why:** Generator was written but not run before the session ended. Would have surfaced immediately on a test run.

**Fix:** Pre-build a `{ing_id: sorted [(date_str, lot_id), ...]}` dict before the batch loop. Use `bisect` or a simple filter on the sorted list to find candidates received before `prod_date`.

**Tags:** generator, performance, genealogy

---

## 2026-06-10 — Missing parent_id in fct_blast_radius recursive CTE

**What failed:** `fct_blast_radius.sql` outputs `(root_lot_id, node_type, node_id, label, depth, path)` but doesn't carry `parent_id` (the node_id of the prior step). The Dagster `genealogy_graph` asset and the FastAPI `/trace` route both need directed edges to build a NetworkX DiGraph — without `parent_id`, edge construction requires a second query or an array-unpacking pass on `path`.

**Why:** Designed the CTE for scope queries first (which only need node lists), then realized NetworkX needs explicit edges.

**Fix:** Add `br.node_id AS parent_id` (or `NULL` for the seed row) to every UNION ALL arm. One column addition, no structural change.

**Tags:** dbt, recursive-cte, networkx, schema

---

## 2026-06-10 — preview_screenshot consistently times out with D3 page

**What failed:** `mcp__Claude_Preview__preview_screenshot` timed out (30s) on every attempt — even after the API was running and the page was fully rendered.

**Why:** Initially the page was blocking on a `fetch()` call to a down API with no timeout, which froze the renderer. Fixed with `AbortController` (5s), but screenshots continued to time out — likely a renderer issue with D3 canvas or SVG paint cycle in the headless browser.

**Fix:** Use `preview_snapshot` instead for DOM/text verification, and `preview_eval` for targeted JS checks. Reserve screenshot attempts for pure layout checks where snapshot isn't enough.

**Tags:** preview, d3, debugging

---

## 2026-06-10 — `uvicorn` not in PATH on Windows (ENOENT)

**What failed:** `preview_start` with `runtimeExecutable: "uvicorn"` failed: `spawn uvicorn ENOENT`. uvicorn is installed (importable in Python) but its script isn't on the system PATH.

**Why:** Windows Store Python installs put scripts in a user-local path that isn't always on PATH.

**Fix:** Use `python -m uvicorn` — set `runtimeExecutable: "python"` and add `"-m", "uvicorn"` as the first two `runtimeArgs`. Works reliably across environments.

**Tags:** windows, uvicorn, preview, launch-json

---

## 2026-06-10 — Silent empty scope panel from wrong argument to renderScopePanel

**What failed:** Scope panel rendered completely empty with no console error. `renderScopePanel(scenario)` was called with the full `ScenarioGraph` object; inside the function `const { scope } = scenario` returned `undefined` because scope is at `scenario.result.scope`.

**Why:** `renderGraph` correctly received `scenario.result`; `renderScopePanel` did not — asymmetric call sites, no type enforcement, JS destructuring fails silently on undefined.

**Fix:** `renderScopePanel(scenario.result)` — one word change at the call site.

**Tags:** frontend, javascript, silent-bug, destructuring

---

## 2026-06-10 — Process: wrote full generator before running minimal version

**What failed:** Wrote ~200 lines of seed generator before executing even a 10-batch smoke test. The O(n²) bug and other likely issues went undetected.

**Lesson:** For generators and data pipelines, write the skeleton → run it with n=10 → verify counts and shape → then scale up. "Write then run" loses cheap feedback from the first run.

**Tags:** process, generators

---

## 2026-06-11 — import.meta.env is a Vite bundler pattern, not a browser primitive

**What failed:** `const API_BASE = import.meta.env?.VITE_API_BASE ?? 'http://localhost:8000/api'` — in a plain static site with no bundler, `import.meta.env` is always `undefined` at runtime. The `??` fallback to localhost always fired, so production would silently hit the local API instead of Fly.io.

**Why:** Pattern copied from Vite project conventions. Without a build step, the bundler never replaces `import.meta.env.VITE_API_BASE` with the actual value.

**Fix:** For no-build static sites, use hostname detection: `const LOCAL = ['localhost','127.0.0.1'].includes(window.location.hostname); const API_BASE = LOCAL ? '...' : '...'`. Zero config, works everywhere.

**Tags:** frontend, deployment, static-site, vite, api-url

---

## 2026-06-11 — wrangler pages domain add does not exist in wrangler v4

**What failed:** `npx wrangler pages domain add recall-blast-radius recall.lailarallc.com` — command not found. Wrangler v4 has no `pages domain` subcommand.

**Why:** Docs or memory from an older wrangler version. The `pages` command group in v4 only has: `dev`, `functions`, `project`, `deployment`, `deploy`, `secret`, `download`.

**Fix:** Use the Cloudflare REST API directly: `POST /accounts/{id}/pages/projects/{name}/domains` with `{"name": "recall.lailarallc.com"}`. Requires `CLOUDFLARE_API_TOKEN` env var (already available). Then create the CNAME DNS record separately via `POST /zones/{zone_id}/dns_records`.

**Tags:** cloudflare, wrangler, deployment, custom-domain

---

## 2026-06-18 — Playfair Display clips at large sizes with line-height: 1

**What failed:** `line-height: 1` on Playfair Display at 64px (`.hook-stat`), 36px (`.scope-headline`), and 28px (`.margin-math__value`) caused visible clipping — 4px overflow on the largest, 2px on the smaller two. ui-review-skill flagged all three as layout FAILs.

**Why:** Playfair Display has taller cap-height and descender metrics than web-safe serifs. `line-height: 1` (exactly the em-square) clips the top and bottom at any size above ~20px.

**Fix:** Set `line-height: 1.1` minimum for any Playfair Display element above 20px. For normal body text the default `1.5` is fine; it's only display-size numbers and headings that need the explicit floor.

**Process sub-failure:** Fixed `.hook-stat` and `.scope-headline` first without grepping for all `line-height: 1` instances — required a second redeploy when `.margin-math__value` also failed. Grep first, fix all at once.

**Tags:** css, typography, playfair-display, ui-review, deployment

---

## 2026-06-11 — wrangler pages deploy fails on dirty working tree without flag

**What failed:** `npx wrangler pages deploy frontend --project-name recall-blast-radius` exited with an error when the working tree had uncommitted changes.

**Why:** Wrangler treats a dirty git working tree as an error by default (it wants a clean source association).

**Fix:** Pass `--commit-dirty=true` to override: `npx wrangler pages deploy frontend --project-name recall-blast-radius --commit-dirty=true`.

**Tags:** cloudflare, wrangler, deployment, git
