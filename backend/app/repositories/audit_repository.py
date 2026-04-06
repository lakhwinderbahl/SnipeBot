from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.audit import AuditLog


class AuditRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, *, user: str, action_type: str, target_scope: str, success: bool, metadata_payload: dict) -> AuditLog:
        row = AuditLog(
            user=user,
            action_type=action_type,
            target_scope=target_scope,
            success=success,
            metadata_payload=metadata_payload,
        )
        self.db.add(row)
        self.db.commit()
        self.db.refresh(row)
        return row

    def list(self, limit: int = 100) -> list[AuditLog]:
        stmt = select(AuditLog).order_by(AuditLog.timestamp.desc()).limit(limit)
        return list(self.db.scalars(stmt))
