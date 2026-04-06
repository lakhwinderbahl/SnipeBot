from app.schemas.dashboard import DashboardSummary
from app.services.audit_service import AuditService
from app.services.report_service import ReportService


class DashboardService:
    def __init__(self, report_service: ReportService, audit_service: AuditService) -> None:
        self.report_service = report_service
        self.audit_service = audit_service

    def summary(self) -> DashboardSummary:
        unassigned = self.report_service.unassigned()
        incomplete = self.report_service.incomplete()
        by_status = self.report_service.by_status()
        total = sum(by_status.values())
        actions = [a.model_dump(mode="json") for a in self.audit_service.list(limit=10)]
        return DashboardSummary(
            total_assets=total,
            unassigned_assets=unassigned.total,
            incomplete_assets=incomplete.total,
            assets_by_status=by_status,
            recent_actions=actions,
        )
