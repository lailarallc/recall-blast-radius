# Positioning Brief: Recall Blast Radius

**Status:** Shipped, live at [recall.lailarallc.com](https://recall.lailarallc.com)
**Updated:** July 13, 2026. Rewritten against the shipped tool. Supersedes the June 10 pre-build brief, whose Scenario B economics ($600K to $1.2M) were a guess made before the cost model existed. Every figure below traces to a repo artifact; the ledger at the end lists each one.
**Dataset disclosure:** Cinderhaven Provisions is synthetic: a fabricated specialty food brand doing $33.2M TTM revenue (retail scan, through 2025-12-27; 50 SKUs, 5 product lines, 6 retailers, genealogy seed=400, registered in `CINDERHAVEN_CANONICAL.md`). Cinderhaven is not a client and its numbers are illustrative. The methodology, the data model, and the deliverables are real.

---

## The Pain

A retailer or the FDA calls: an ingredient lot is implicated. For foods on FDA's Food Traceability List, FSMA 204 requires the records to reach FDA within 24 hours of a request, or a reasonable time FDA agrees to ([FDA, FSMA Final Rule on Requirements for Additional Traceability Records](https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods), content current as of 2026-11-04, opened 2026-12-06). If the genealogy that answers "which of our lots used it, which SKUs, which retailers, how many cases are still out there" lives in three places that have never been joined (the co-packer's batch records, the 3PL's shipment logs, and the ERP), the honest internal answer is "give us three days," and product keeps selling through while the days pass.

FSMA 204 puts a date on this: traceability records at each Critical Tracking Event for foods on the Food Traceability List. Congress directed FDA not to enforce the rule before July 20, 2028, and FDA has proposed moving the compliance date to match; the proposal is not final ([FDA, FSMA Final Rule on Requirements for Additional Traceability Records](https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods), content current as of 2026-11-04, opened 2026-12-06). Hot sauces, spice blends and dried chili flakes are not on the list. The rule reaches a food that contains a listed food only while that ingredient stays in its listed form, such as fresh peppers ([FDA Food Traceability List](https://www.fda.gov/food/food-safety-modernization-act-fsma/food-traceability-list), content current as of 2026-07-24, opened 2026-12-06).

## What Shipped

An interactive trace-forward graph. Pick a contaminated input (ingredient lot, production batch, packaging lot) and watch it propagate through the genealogy: ingredient → batch → finished-goods lot → shipment → DC → retailer. A scope panel updates live: lots and SKUs affected, cases still in channel versus sold through, direct retrieval cost, and the trading-partner notification list. Around the graph: an FSMA 204 KDE/CTE mapping table (17 KDEs across Receiving, Transformation, and Shipping; two gaps, both BOL reference documents) and a ten-question traceability readiness checklist.

Three preset scenarios carry the argument.

## The Number That Carries the Piece: 47.8×

Scenario A is the contained case. One chili-flakes lot went into one production batch: 1 SKU, 121 cases in channel, three retailers to notify, $1,089 to $1,694 to retrieve. A spreadsheet and a long afternoon handle it.

Scenario B is the same ingredient at the same brand, except the co-manufacturer drew from that lot across 23 production batches. The result: 23 finished-goods lots, 14 SKUs across two of Cinderhaven's five product lines, all six retailers on the notification list, 5,785 cases still in channel: 47.8 times Scenario A's in-channel exposure, from one shared ingredient lot. Nothing about the contamination changed. The BOM position did.

Scenario C shows that packaging needs lot tracking too. One lot of bottle caps fails to seal. Cinderhaven buys the caps and supplies both co-packers, so the lot reaches all ten Artisan Sauces: 20 finished-goods lots, 5,417 cases in channel, $49K to $76K to retrieve. That is 44.8 times Scenario A, with no bad ingredient anywhere.

## The Cost Framing, Stated Honestly

The tool prices Scenario B at $52,065 to $80,990. That figure is total direct retrieval cost, and it is deliberately narrow: 5,785 in-channel cases × $9 to $14 per case (disposal $4, freight $1.50, retailer handling fees $2.50, administration $1). It excludes sold-through units, lab testing, legal, PR, disposal of returned consumer units, lost shelf placement, and brand damage. It also assumes the recall is scoped to exactly the 23 affected lots, which is the entire premise of the tool.

Set that against Scenario C, the bottle-cap lot, on the same per-case model: $48,753 to $75,838. Each figure is what Cinderhaven pays to retrieve exactly what one lot touched, and each is only possible because the genealogy says which lots those are. Without it, the scope is every lot the brand cannot prove is clean, and the tool does not price that.

One footnote on the superseded brief: its $600K to $1.2M "Scenario B" guess overshot the modeled figure by an order of magnitude. That is what modeling instead of asserting buys.

## The Gap Is Genealogy Data, Not Software

The graph looks like a visualization problem. It is not. The engagement-shaped problem is a brand whose lot genealogy does not exist as data: it sits in co-packer batch records with inconsistent lot-code formats, lot codes change at repack, catch-weight items break unit math, or the 3PL logs identify pallets (SSCC), not lots. Reconstructing the genealogy from those sources is the work. The tool demonstrates what the reconstructed data makes possible; the reconstruction is what Lailara sells.

## Audience and Offering

- **Primary:** the CEO, for whom Scenario B is the framing that lands: one shared ingredient lot reaching 14 SKUs and every retailer.
- **Secondary:** the QA manager who runs the brand's mock recalls, and the insurance broker.
- **Offering:** Traceability Readiness Assessment: fixed-fee, two weeks, $15K to $25K. KDE/CTE gap map against FSMA 204, lot-genealogy data assessment, a timed mock-recall drill with a blast-radius report, and a remediation roadmap. Client lift: batch record samples, a shipment log export, ERP production data, and one ops contact for 2 to 3 hours.

## Distribution

- **Portfolio:** "Risk & Traceability" engagement card on /work.
- **LinkedIn:** screen capture of the Scenario B fan-out. Draft lives at `drafts/linkedin-post-draft.md`, figures verified against the cache.
- **SEO:** FSMA 204 compliance for specialty food, mock recall exercise, lot traceability for small manufacturers.
- **Lead magnet:** the ten-question readiness checklist.

## Figure Ledger

Every number in this brief, and where it lives in the repo.

| Figure | Value | Source artifact |
|---|---|---|
| Scenario A scope | 1 SKU, 1 lot, 121 cases in channel, 3 retailers | `pipeline/cache/scenario_graphs.json` (scenario A `scope`) |
| Scenario A retrieval cost | $1,089 to $1,694 | `pipeline/cache/scenario_graphs.json` (scenario A `cost_low`/`cost_high`) |
| Scenario B scope | 23 lots, 14 SKUs, 2 product lines (AS, SC), 6 retailers, 5,785 cases in channel, 23,842 sold through | `pipeline/cache/scenario_graphs.json` (scenario B `scope` + node inventory); `frontend/index.html` narrative |
| Blast-radius multiplier | 47.8× (5,785 ÷ 121 in-channel cases) | `pipeline/cache/scenario_graphs.json`; stated in `frontend/index.html` |
| Scenario B retrieval cost | $52,065 to $80,990 (margin math; checklist 07 rounds to $52K to $81K) | `pipeline/cache/scenario_graphs.json`; `frontend/index.html` margin-math block |
| Scenario C scope | 20 lots, 10 SKUs, 6 retailers, 5,417 cases in channel, 20,623 sold through, $48,753 to $75,838 | `pipeline/cache/scenario_graphs.json` (scenario C `scope`) |
| Cost model | $9 to $14 per in-channel case: disposal $4 + freight $1.50 + retailer fees $2.50 + admin $1; direct retrieval only | `data/models/genealogy/fct_blast_radius_scope.sql` (duplicated in `pipeline/graph.py`) |
| FSMA 204 earliest enforcement | July 20, 2028 (Continuing Appropriations Act of 2026; FDA's proposed rule FR Doc. 2025-14967 is not final) | FDA FSMA 204 rule page, opened 2026-12-06; `frontend/index.html` evidence footnote |
| KDE/CTE coverage | 17 KDEs, 2 gaps (BOL reference docs) | `frontend/index.html` KDE table |
| Dataset baseline | 50 SKUs, 5 product lines, 6 retailers, seed=400, synthetic | `README.md` data contract |
| Offering price | $15K to $25K fixed-fee assessment | carried from the June 10 brief (business decision, not a computed figure) |
