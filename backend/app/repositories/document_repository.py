from sqlalchemy.orm import Session

from app.models.document import GeneratedDocument


class DocumentRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, *, created_by: str, document_type: str, asset_tag: str, file_path: str) -> GeneratedDocument:
        row = GeneratedDocument(
            created_by=created_by,
            document_type=document_type,
            asset_tag=asset_tag,
            file_path=file_path,
        )
        self.db.add(row)
        self.db.commit()
        self.db.refresh(row)
        return row
