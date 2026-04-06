from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.auth.deps import CurrentUser, require_permission
from app.schemas.disposal import (
    DisposalGenerateRequest,
    DisposalGenerateResponse,
    DisposalPreviewRequest,
    DisposalPreviewResponse,
)
from app.services.audit_service import AuditService
from app.services.disposal_service import DisposalService

router = APIRouter()


@router.post("/preview", response_model=DisposalPreviewResponse)
def preview_disposal(
    payload: DisposalPreviewRequest,
    db: Session = Depends(get_db_session),
    user: CurrentUser = Depends(require_permission("disposal:generate")),
) -> DisposalPreviewResponse:
    service = DisposalService(db)
    result = service.preview(payload.asset_tags)
    AuditService(db).log(
        user=user.username,
        action_type="disposal_preview",
        target_scope="assets",
        success=True,
        metadata_payload={"requested": len(payload.asset_tags), "valid": len(result.valid_assets)},
    )
    return result


@router.post("/generate", response_model=DisposalGenerateResponse)
def generate_disposal(
    payload: DisposalGenerateRequest,
    db: Session = Depends(get_db_session),
    user: CurrentUser = Depends(require_permission("disposal:generate")),
) -> DisposalGenerateResponse:
    service = DisposalService(db)
    result = service.generate(tags=payload.asset_tags, username=user.username)
    AuditService(db).log(
        user=user.username,
        action_type="disposal_generate",
        target_scope="documents",
        success=True,
        metadata_payload={"generated_count": result.generated_count, "download_path": result.download_path},
    )
    return result
