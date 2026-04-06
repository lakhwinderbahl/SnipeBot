from app.schemas.assets import Asset
from app.utils.validators import incomplete_reasons, is_incomplete


def test_incomplete_rules_detect_missing_serial_and_location() -> None:
    asset = Asset(asset_tag="A1", status="Deployed")
    reasons = incomplete_reasons(asset)
    assert "missing_serial" in reasons
    assert "missing_location" in reasons
    assert is_incomplete(asset)


def test_assigned_status_without_user_is_incomplete() -> None:
    asset = Asset(asset_tag="A2", status="Assigned", serial="s", location="HQ")
    assert "assigned_status_without_user" in incomplete_reasons(asset)
