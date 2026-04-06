from fastapi import APIRouter, Depends, Query
from fastapi.responses import PlainTextResponse

from app.auth.deps import CurrentUser, require_permission
from app.schemas.reports import ReportResponse, ReportSummaryResponse
from app.services.report_service import ReportService

router = APIRouter()


@router.get("/unassigned", response_model=ReportResponse)
def unassigned(_: CurrentUser = Depends(require_permission("reports:read"))) -> ReportResponse:
    return ReportService().unassigned()


@router.get("/incomplete", response_model=ReportResponse)
def incomplete(_: CurrentUser = Depends(require_permission("reports:read"))) -> ReportResponse:
    return ReportService().incomplete()


@router.get("/by-location", response_model=ReportSummaryResponse)
def by_location(_: CurrentUser = Depends(require_permission("reports:read"))) -> ReportSummaryResponse:
    return ReportSummaryResponse(counts=ReportService().by_location())


@router.get("/by-status", response_model=ReportSummaryResponse)
def by_status(_: CurrentUser = Depends(require_permission("reports:read"))) -> ReportSummaryResponse:
    return ReportSummaryResponse(counts=ReportService().by_status())


@router.get("/export")
def export(report: str = Query(pattern="^(unassigned|incomplete)$"), _: CurrentUser = Depends(require_permission("reports:read"))) -> PlainTextResponse:
    service = ReportService()
    payload = service.unassigned() if report == "unassigned" else service.incomplete()
    csv_data = service.export_csv(payload)
    return PlainTextResponse(
        content=csv_data,
        headers={"Content-Disposition": f"attachment; filename={report}.csv"},
        media_type="text/csv",
    )
