from pydantic import BaseModel

from app.schemas.assets import Asset


class ReportResponse(BaseModel):
    report_name: str
    total: int
    items: list[Asset]


class ReportSummaryResponse(BaseModel):
    counts: dict[str, int]
