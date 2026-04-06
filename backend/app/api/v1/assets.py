from fastapi import APIRouter, Depends, Query

from app.auth.deps import CurrentUser, require_permission
from app.schemas.assets import Asset, AssetSearchResponse
from app.services.asset_service import AssetService

router = APIRouter()


@router.get("/search", response_model=AssetSearchResponse)
def search_assets(
    search: str | None = None,
    location: str | None = None,
    status: str | None = None,
    model: str | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
    _: CurrentUser = Depends(require_permission("assets:read")),
) -> AssetSearchResponse:
    return AssetService().search(
        search=search,
        location=location,
        status=status,
        model=model,
        page=page,
        page_size=page_size,
    )


@router.get("/{asset_tag}", response_model=Asset)
def get_asset(asset_tag: str, _: CurrentUser = Depends(require_permission("assets:read"))) -> Asset:
    return AssetService().get_by_tag(asset_tag)
