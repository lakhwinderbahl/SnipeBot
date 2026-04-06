from datetime import datetime

from pydantic import BaseModel


class AuditRecord(BaseModel):
    timestamp: datetime
    user: str
    action_type: str
    target_scope: str
    success: bool
    metadata_payload: dict
