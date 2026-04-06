from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.db import Base
from app.services.disposal_service import DisposalService


class FakeAssetService:
    def get_by_tag(self, asset_tag: str):
        if asset_tag == "BAD":
            raise ValueError("missing")
        from app.schemas.assets import Asset

        return Asset(asset_tag=asset_tag, name="Laptop")


def test_preview_separates_invalid_tags() -> None:
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    db = Session()

    svc = DisposalService(db, asset_service=FakeAssetService())
    result = svc.preview(["A1", "BAD"])
    assert len(result.valid_assets) == 1
    assert result.invalid_tags == ["BAD"]
