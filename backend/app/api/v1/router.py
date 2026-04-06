from fastapi import APIRouter

from app.api.v1 import assets, audit, dashboard, disposal, health, reports, settings

router = APIRouter()
router.include_router(health.router, tags=["health"])
router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
router.include_router(assets.router, prefix="/assets", tags=["assets"])
router.include_router(reports.router, prefix="/reports", tags=["reports"])
router.include_router(disposal.router, prefix="/disposal", tags=["disposal"])
router.include_router(audit.router, prefix="/audit", tags=["audit"])
router.include_router(settings.router, prefix="/settings", tags=["settings"])
