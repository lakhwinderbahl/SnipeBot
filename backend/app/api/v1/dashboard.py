from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.auth.deps import CurrentUser, require_permission
from app.schemas.dashboard import DashboardSummary
from app.services.audit_service import AuditService
from app.services.dashboard_service import DashboardService
from app.services.report_service import ReportService

router = APIRouter()


@router.get("/summary", response_model=DashboardSummary)
def summary(
    db: Session = Depends(get_db_session),
    _: CurrentUser = Depends(require_permission("dashboard:read")),
) -> DashboardSummary:
    return DashboardService(ReportService(), AuditService(db)).summary()
