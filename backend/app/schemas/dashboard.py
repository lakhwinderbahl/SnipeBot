from pydantic import BaseModel


class DashboardSummary(BaseModel):
    total_assets: int
    unassigned_assets: int
    incomplete_assets: int
    assets_by_status: dict[str, int]
    recent_actions: list[dict]
