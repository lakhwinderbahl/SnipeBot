from pydantic import BaseModel, Field, field_validator

from app.schemas.assets import Asset


class DisposalPreviewRequest(BaseModel):
    asset_tags: list[str] = Field(min_length=1)

    @field_validator("asset_tags")
    @classmethod
    def normalize_tags(cls, value: list[str]) -> list[str]:
        return [tag.strip().upper() for tag in value if tag.strip()]


class DisposalPreviewResponse(BaseModel):
    valid_assets: list[Asset]
    invalid_tags: list[str]


class DisposalGenerateRequest(DisposalPreviewRequest):
    pass


class DisposalGenerateResponse(BaseModel):
    generated_count: int
    download_path: str
    files: list[str]
