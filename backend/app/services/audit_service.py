from sqlalchemy.orm import Session

from app.repositories.audit_repository import AuditRepository
from app.schemas.audit import AuditRecord


class AuditService:
    def __init__(self, db: Session) -> None:
        self.repo = AuditRepository(db)

    def log(self, *, user: str, action_type: str, target_scope: str, success: bool = True, metadata_payload: dict | None = None) -> None:
        self.repo.create(
            user=user,
            action_type=action_type,
            target_scope=target_scope,
            success=success,
            metadata_payload=metadata_payload or {},
        )

    def list(self, limit: int = 100) -> list[AuditRecord]:
        return [AuditRecord.model_validate(x, from_attributes=True) for x in self.repo.list(limit=limit)]
