from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.auth.deps import CurrentUser, require_permission
from app.schemas.audit import AuditRecord
from app.services.audit_service import AuditService

router = APIRouter()


@router.get("", response_model=list[AuditRecord])
def list_audit(
    db: Session = Depends(get_db_session),
    _: CurrentUser = Depends(require_permission("audit:read")),
) -> list[AuditRecord]:
    return AuditService(db).list(limit=100)
