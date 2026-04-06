from pydantic import BaseModel, Field


class Asset(BaseModel):
    asset_tag: str
    name: str | None = None
    serial: str | None = None
    assigned_user: str | None = None
    location: str | None = None
    status: str | None = None
    model: str | None = None
    manufacturer: str | None = None
    notes: str | None = None


class AssetSearchResponse(BaseModel):
    total: int
    page: int = Field(ge=1)
    page_size: int = Field(ge=1, le=200)
    items: list[Asset]
