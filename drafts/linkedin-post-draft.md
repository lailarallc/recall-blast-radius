# LinkedIn post draft: Recall Blast Radius

> **Draft only, not posted.** Review, attach a screen capture of the
> Scenario B graph (the shared-ingredient fan-out at recall.lailarallc.com,
> "Scenario B" tab), and post manually. Figures below are verified against
> the scenario cache (`pipeline/cache/scenario_graphs.json`), 2026-07-13; cost
> paragraph revised 2026-12-06 (D-021: no outside recall-cost figure); FSMA 204
> line sourced to FDA's rule page, opened 2026-12-06.

---

It's 2pm on a Friday. Your supplier just called: one ingredient lot failed a pathogen test.

How bad this gets is already decided. It was decided months ago, every time your co-manufacturer drew from the same pallet of chili flakes for another production run.

I modeled this on a synthetic specialty food brand doing $33.2M TTM (retail scan, through 2025-12-27):

Scenario A: the lot went into one production run. A contained, documented retrieval.

Scenario B: the same lot fed 23 production batches. 23 affected lots. 14 SKUs across two product lines. 6 retailers to notify. 5,785 cases still in channel. That's 47.8× the blast radius of Scenario A, from one shared ingredient lot.

What it costs to retrieve, at $9 to $14 per case still in channel: Scenario B, $52,065 to $80,990. Scenario C, one lot of bottle caps that reached ten sauces from two co-packers: $48,753 to $75,838. Both figures hold only because the recall is scoped to exactly the lots one failure touched. That scoping needs the batch genealogy.

The difference between A and B isn't ingredient risk. It's whether the batch genealogy exists when the phone rings. For foods on FDA's Food Traceability List, FSMA 204 requires those records within 24 hours of a request. Congress directed FDA not to enforce it before July 20, 2028 (FDA, https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods, opened 2026-12-06).

I built an interactive version. Trace any lot forward and watch the blast radius draw itself: https://recall.lailarallc.com

---

*Alt text for the screen capture: "Network graph showing one ingredient lot fanning out through 23 production batches into 14 SKUs, ending at 6 retailers, with 5,785 cases in channel."*
