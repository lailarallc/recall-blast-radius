"""
API-layer tests — routing and validation paths that need no live database.

/api/scenarios reads the committed pipeline/cache/scenario_graphs.json.
"""
from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_scenarios_served_from_cache():
    resp = client.get("/api/scenarios")
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) == 3
    assert {s["id"] for s in data} == {"A", "B", "C"}
    for s in data:
        assert s["result"]["nodes"], f"scenario {s['id']} has no nodes"
        assert "cases_in_channel" in s["result"]["scope"]


def test_unused_routes_are_gone():
    """The page reads only /api/scenarios; /api/trace and /api/lots were removed."""
    assert client.post("/api/trace", json={"lot_id": "ING-001"}).status_code in (404, 405)
    assert client.get("/api/lots").status_code == 404


def test_cors_allows_the_site_only():
    site = client.get("/api/scenarios", headers={"Origin": "https://recall.lailarallc.com"})
    assert site.headers.get("access-control-allow-origin") == "https://recall.lailarallc.com"
    preview = client.get("/api/scenarios", headers={"Origin": "https://abc123.recall-blast-radius.pages.dev"})
    assert preview.headers.get("access-control-allow-origin") == "https://abc123.recall-blast-radius.pages.dev"
    other = client.get("/api/scenarios", headers={"Origin": "https://example.com"})
    assert "access-control-allow-origin" not in other.headers
