import io
import zipfile
from pathlib import Path

from sqlalchemy.orm import Session

from app.documents.pdf_generator import DisposalPdfGenerator
from app.documents.storage import FileStorage
from app.repositories.document_repository import DocumentRepository
from app.schemas.disposal import DisposalGenerateResponse, DisposalPreviewResponse
from app.services.asset_service import AssetService


class DisposalService:
    def __init__(self, db: Session, asset_service: AssetService | None = None) -> None:
        self.asset_service = asset_service or AssetService()
        self.storage = FileStorage()
        self.generator = DisposalPdfGenerator()
        self.docs_repo = DocumentRepository(db)

    def preview(self, tags: list[str]) -> DisposalPreviewResponse:
        valid_assets = []
        invalid = []
        for tag in tags:
            try:
                valid_assets.append(self.asset_service.get_by_tag(tag))
            except Exception:
                invalid.append(tag)
        return DisposalPreviewResponse(valid_assets=valid_assets, invalid_tags=invalid)

    def generate(self, *, tags: list[str], username: str) -> DisposalGenerateResponse:
        preview = self.preview(tags)
        files: list[Path] = []
        for asset in preview.valid_assets:
            path = self.storage.safe_path(f"disposal_{asset.asset_tag}.pdf")
            self.generator.generate_asset_pdf(asset, path)
            files.append(path)
            self.docs_repo.create(
                created_by=username,
                document_type="disposal_pdf",
                asset_tag=asset.asset_tag,
                file_path=str(path),
            )

        if not files:
            return DisposalGenerateResponse(generated_count=0, download_path="", files=[])

        if len(files) == 1:
            return DisposalGenerateResponse(generated_count=1, download_path=str(files[0]), files=[str(files[0])])

        zip_path = self.storage.safe_path("disposal_bundle.zip")
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in files:
                zf.writestr(f.name, f.read_bytes())

        return DisposalGenerateResponse(generated_count=len(files), download_path=str(zip_path), files=[str(x) for x in files])
