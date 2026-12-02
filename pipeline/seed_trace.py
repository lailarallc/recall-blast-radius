"""
Trace the preset scenarios straight from the seed rows, with no database.

Gives the same rows and scope as the dbt models and packaging_lot_rows /
packaging_lot_scope do from Postgres. Tests use it to prove the committed
scenario cache matches the generator.
"""
from pipeline.graph import (
    aggregate_shipments, build_graph, graph_to_api_format,
)

COST_LOW, COST_HIGH = 9.0, 14.0  # keep in sync with graph.py and fct_blast_radius_scope.sql


def trace(data: dict, root_type: str, root_id: str) -> dict:
    """One trace-forward result, with real retailer names."""
    if root_type == "packaging_lot":
        link, key, root_label = data["batch_packaging_map"], "packaging_lot_id", root_id
    else:
        link, key = data["batch_ingredient_map"], "ingredient_lot_id"
        lot = next(r for r in data["ingredient_lots"] if r["ingredient_lot_id"] == root_id)
        root_label = next(i["name"] for i in data["ingredients"]
                          if i["ingredient_id"] == lot["ingredient_id"])
    batches = {b["batch_id"]: b for b in data["production_batches"]}
    ships = {s["shipment_id"]: s for s in data["shipments"]}
    names = {r["retailer_id"]: r["name"] for r in data["retailers"]}
    hit = {r["batch_id"] for r in link if r[key] == root_id}
    lots = [f for f in data["fg_lots"] if f["batch_id"] in hit]
    lot_ids = {f["fg_lot_id"] for f in lots}
    slm = [s for s in data["shipment_lot_map"] if s["fg_lot_id"] in lot_ids]

    rows = [(root_id, root_type, root_id, root_label, 0, None)]
    rows += [(root_id, "batch", b, batches[b]["co_packer_batch_code"], 1, root_id) for b in sorted(hit)]
    rows += [(root_id, "fg_lot", f["fg_lot_id"], f["internal_lot_code"], 2, f["batch_id"]) for f in lots]
    rows += [(root_id, "shipment", s["shipment_id"], ships[s["shipment_id"]]["ship_date"], 3, s["fg_lot_id"])
             for s in slm]
    rows += [(root_id, "retailer", ships[s["shipment_id"]]["retailer_id"],
              names[ships[s["shipment_id"]]["retailer_id"]], 4, s["shipment_id"]) for s in slm]

    in_channel = sum(s["cases_in_channel"] for s in slm)
    scope = {
        "lots_affected":      len(lots),
        "skus_affected":      len({f["sku_id"] for f in lots}),
        "cases_in_channel":   in_channel,
        "cases_sold_through": sum(s["cases_sold_through"] for s in slm),
        "cost_low":           round(in_channel * COST_LOW, 2),
        "cost_high":          round(in_channel * COST_HIGH, 2),
        "notification_list":  sorted({names[ships[s["shipment_id"]]["retailer_id"]] for s in slm}),
    }
    return graph_to_api_format(aggregate_shipments(build_graph(rows)), root_id, scope)
