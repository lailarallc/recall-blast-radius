import json
import logging
from pathlib import Path

from fastapi import APIRouter, HTTPException

from api.models.genealogy import ScenarioGraph

logger = logging.getLogger(__name__)

router = APIRouter()

SCENARIO_CACHE = Path(__file__).parent.parent.parent / "pipeline" / "cache" / "scenario_graphs.json"


@router.get("/scenarios", response_model=list[ScenarioGraph])
def get_scenarios():
    """Return the three preset blast-radius scenario graphs (pre-computed cache)."""
    if not SCENARIO_CACHE.exists():
        logger.error(
            "Scenario cache not built yet at %s — run the genealogy_graph "
            "Dagster asset to materialize it.",
            SCENARIO_CACHE,
        )
        raise HTTPException(
            status_code=503,
            detail="Scenario data is temporarily unavailable — please try again in a minute.",
        )
    return json.loads(SCENARIO_CACHE.read_text())
