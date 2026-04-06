from app.clients.snipeit_client import SnipeITClient
from app.schemas.assets import Asset, AssetSearchResponse
from app.utils.asset_normalizer import AssetNormalizer


class AssetService:
    def __init__(self, client: SnipeITClient | None = None) -> None:
        self.client = client or SnipeITClient()

    def search(
        self,
        *,
        search: str | None,
        location: str | None,
        status: str | None,
        model: str | None,
        page: int,
        page_size: int,
    ) -> AssetSearchResponse:
        offset = (page - 1) * page_size
        data = self.client.search_assets(
            search=search,
            location=location,
            status=status,
            model=model,
            offset=offset,
            limit=page_size,
        )
        items = [AssetNormalizer.from_snipeit(r) for r in data.get("rows", [])]
        return AssetSearchResponse(total=data.get("total", len(items)), page=page, page_size=page_size, items=items)

    def get_by_tag(self, asset_tag: str) -> Asset:
        row = self.client.get_asset_by_tag(asset_tag)
        return AssetNormalizer.from_snipeit(row)
