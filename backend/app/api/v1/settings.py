from fastapi import APIRouter, Depends

from app.auth.deps import CurrentUser, require_permission
from app.auth.roles import PERMISSIONS
from app.core.config import get_settings
from app.schemas.settings import SettingsStatusResponse

router = APIRouter()


@router.get("/status", response_model=SettingsStatusResponse)
def status(_: CurrentUser = Depends(require_permission("settings:read"))) -> SettingsStatusResponse:
    settings = get_settings()
    return SettingsStatusResponse(
        environment=settings.app_env,
        app_version=settings.app_version,
        snipeit_base_url=settings.snipeit_base_url,
        output_dir=str(settings.output_dir),
        roles={k.value: sorted(v) for k, v in PERMISSIONS.items()},
    )
