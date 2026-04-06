import csv
import io
from collections import Counter

from app.clients.snipeit_client import SnipeITClient
from app.schemas.assets import Asset
from app.schemas.reports import ReportResponse
from app.utils.asset_normalizer import AssetNormalizer
from app.utils.validators import is_incomplete


class ReportService:
    def __init__(self, client: SnipeITClient | None = None) -> None:
        self.client = client or SnipeITClient()

    def _all_assets(self, limit: int = 500) -> list[Asset]:
        data = self.client.get_assets_paginated(offset=0, limit=limit)
        return [AssetNormalizer.from_snipeit(row) for row in data.get("rows", [])]

    def unassigned(self) -> ReportResponse:
        assets = [a for a in self._all_assets() if not a.assigned_user]
        return ReportResponse(report_name="unassigned", total=len(assets), items=assets)

    def incomplete(self) -> ReportResponse:
        assets = [a for a in self._all_assets() if is_incomplete(a)]
        return ReportResponse(report_name="incomplete", total=len(assets), items=assets)

    def by_location(self) -> dict[str, int]:
        counts = Counter((a.location or "Unknown") for a in self._all_assets())
        return dict(counts)

    def by_status(self) -> dict[str, int]:
        counts = Counter((a.status or "Unknown") for a in self._all_assets())
        return dict(counts)

    def export_csv(self, report: ReportResponse) -> str:
        out = io.StringIO()
        writer = csv.DictWriter(out, fieldnames=["asset_tag", "name", "serial", "assigned_user", "location", "status", "model"])
        writer.writeheader()
        for a in report.items:
            writer.writerow(a.model_dump(include=set(writer.fieldnames)))
        return out.getvalue()
