from fastapi import APIRouter

from app.clients.snipeit_client import SnipeITClient
from app.core.config import get_settings

router = APIRouter()


@router.get("/health")
def health() -> dict:
    settings = get_settings()
    snipeit_ok = False
    try:
        snipeit_ok = SnipeITClient().ping()
    except Exception:
        snipeit_ok = False
    return {"status": "ok", "environment": settings.app_env, "snipeit_connectivity": snipeit_ok}
