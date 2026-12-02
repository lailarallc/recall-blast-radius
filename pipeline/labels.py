"""
Public labels for retailers.

The seed and database keep the real names. Anything served to the page swaps
them for the fleet labels in reference/retailer_display_labels.json, because
the page shows Cinderhaven dollar figures beside the retailer list.
"""
import json
from pathlib import Path

_PATH = Path(__file__).parent.parent / "reference" / "retailer_display_labels.json"
_RETAILERS = json.loads(_PATH.read_text(encoding="utf-8"))["retailers"]

# real name -> label (first letter upper case for a list)
NAME_TO_LABEL = {r["name"]: r["label"][0].upper() + r["label"][1:] for r in _RETAILERS.values()}
# real id -> id built from the label (the id shows in the pinned card)
ID_TO_PUBLIC = {rid: "RET-" + r["label"].upper().replace(" ", "-") for rid, r in _RETAILERS.items()}


def public_result(result: dict) -> dict:
    """Return a trace result with every retailer name and id relabelled.

    A retailer with no label raises KeyError, so an unmapped name cannot ship.
    """
    nodes = [
        {**n, "id": ID_TO_PUBLIC[n["id"]], "label": NAME_TO_LABEL[n["label"]]}
        if n["type"] == "retailer" else n
        for n in result["nodes"]
    ]
    edges = [
        {"source": ID_TO_PUBLIC.get(e["source"], e["source"]),
         "target": ID_TO_PUBLIC.get(e["target"], e["target"])}
        for e in result["edges"]
    ]
    scope = {**result["scope"],
             "notification_list": sorted(NAME_TO_LABEL[n] for n in result["scope"]["notification_list"])}
    return {**result, "nodes": nodes, "edges": edges, "scope": scope}
