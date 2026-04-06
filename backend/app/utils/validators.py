from app.schemas.assets import Asset


DEFAULT_ASSIGNED_STATUSES = {"deployed", "assigned", "in use"}


def incomplete_reasons(asset: Asset, assigned_statuses: set[str] | None = None) -> list[str]:
    statuses = assigned_statuses or DEFAULT_ASSIGNED_STATUSES
    reasons: list[str] = []

    if not asset.serial:
        reasons.append("missing_serial")
    if not asset.location:
        reasons.append("missing_location")
    if (asset.status or "").strip().lower() in statuses and not asset.assigned_user:
        reasons.append("assigned_status_without_user")
    return reasons


def is_incomplete(asset: Asset, assigned_statuses: set[str] | None = None) -> bool:
    return len(incomplete_reasons(asset, assigned_statuses)) > 0
