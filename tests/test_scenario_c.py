"""Scenario C: the bottle-cap lot. The committed cache must match the generator."""
import importlib
import json
import re
from pathlib import Path

import pytest

import pipeline.generate_genealogy as gen
from pipeline.labels import NAME_TO_LABEL, public_result
from pipeline.seed_trace import trace

ROOT = Path(__file__).parent.parent
CACHE = ROOT / "pipeline" / "cache" / "scenario_graphs.json"


@pytest.fixture(scope="module")
def data():
    # the generator's rng is module-level, so reload for a fresh seed=400 stream
    return importlib.reload(gen).generate_all()


@pytest.fixture(scope="module")
def cache():
    return json.loads(CACHE.read_text(encoding="utf-8"))


def test_cache_matches_seed(data, cache):
    assert len(data["scenarios"]) == len(cache) == 3
    for s, c in zip(data["scenarios"], cache):
        want = public_result(trace(data, s["root_node_type"], s["root_node_id"]))
        assert c == {"id": s["scenario_id"], "title": s["title"],
                     "description": s["description"], "result": want}


def test_scenario_c_scope(cache):
    scope = dict(cache[2]["result"]["scope"])
    assert len(scope.pop("notification_list")) == 6
    assert scope == {"lots_affected": 20, "skus_affected": 10, "cases_in_channel": 5417,
                     "cases_sold_through": 20623, "cost_low": 48753.0, "cost_high": 75838.0}


def test_scenarios_a_and_b_unchanged(cache):
    got = [(c["result"]["scope"]["lots_affected"], c["result"]["scope"]["cases_in_channel"],
            c["result"]["scope"]["cases_sold_through"]) for c in cache[:2]]
    assert got == [(1, 121, 1020), (23, 5785, 23842)]


def test_cap_lot_is_physically_possible(data):
    batches = {b["batch_id"]: b for b in data["production_batches"]}
    used = [batches[m["batch_id"]] for m in data["batch_packaging_map"]]
    assert {b["sku_id"] for b in used} == set(gen.BOTTLES_PER_CASE)
    assert {b["co_packer_id"] for b in used} == {"CP-EAST", "CP-CENTRAL"}
    assert min(b["production_date"] for b in used) >= gen.CAP_LOT["received_date"]
    caps = sum(b["batch_quantity_cases"] * gen.BOTTLES_PER_CASE[b["sku_id"]] for b in used)
    assert caps == 489_624 <= gen.CAP_LOT["quantity_units"]


def test_no_shipment_after_data_end(data):
    assert max(s["ship_date"] for s in data["shipments"]) <= gen.DATA_END.isoformat()
    assert {m["shipment_id"] for m in data["shipment_lot_map"]} == {s["shipment_id"] for s in data["shipments"]}


def test_no_real_retailer_name_is_served(cache):
    text = json.dumps(cache) + (ROOT / "frontend" / "index.html").read_text(encoding="utf-8")
    for name, label in NAME_TO_LABEL.items():
        if name != label:
            assert name.lower() not in text.lower()
            assert name.replace(" ", "").upper() not in text


def test_unlabelled_retailer_cannot_ship():
    result = {"lot_id": "x", "edges": [], "nodes": [],
              "scope": {"notification_list": ["Unknown Stores"]}}
    with pytest.raises(KeyError):
        public_result(result)


def test_page_copy(cache):
    page = (ROOT / "frontend" / "index.html").read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", page)
    served = page + json.dumps(cache, ensure_ascii=False)
    assert not re.search("[–—]", served)
    assert "fictional company" in flat and "synthetic dataset" in flat
    assert "Cinderhaven buys the bottle caps and supplies both co-packers" in flat
    assert "earliest date FDA may enforce" in flat and "not final" in flat
    assert "compliance deadline" not in flat


def test_no_outside_recall_cost_comparison(cache):
    """D-021: the page compares only Cinderhaven's own modeled costs. No $10M, no EBITDA years."""
    served = " ".join((ROOT / f).read_text(encoding="utf-8")
                       for f in ("frontend/index.html", "frontend/src/app.js", "README.md"))
    flat = re.sub(r"\s+", " ", served + json.dumps(cache, ensure_ascii=False))
    for gone in ("$10M", "10 million", "EBITDA", "years of earnings", "2.7 years",
                 "Deloitte", "Reliable Media", "reliamag", "full recall", "11%"):
        assert gone.lower() not in flat.lower(), gone
    c = cache[2]["result"]["scope"]
    assert f"${c['cost_low']:,.0f} to ${c['cost_high']:,.0f}" == "$48,753 to $75,838"
    page = re.sub(r"\s+", " ", (ROOT / "frontend" / "index.html").read_text(encoding="utf-8"))
    assert page.count("$48,753 to $75,838") == 2  # hook and margin math
    assert "Sources, all opened 2026-12-06." in page
