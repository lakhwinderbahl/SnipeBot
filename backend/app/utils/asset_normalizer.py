from app.schemas.assets import Asset


class AssetNormalizer:
    @staticmethod
    def from_snipeit(raw: dict) -> Asset:
        return Asset(
            asset_tag=raw.get("asset_tag") or raw.get("asset_tag", "UNKNOWN"),
            name=raw.get("name"),
            serial=raw.get("serial"),
            assigned_user=(raw.get("assigned_to") or {}).get("name") if isinstance(raw.get("assigned_to"), dict) else None,
            location=(raw.get("location") or {}).get("name") if isinstance(raw.get("location"), dict) else None,
            status=(raw.get("status_label") or {}).get("name") if isinstance(raw.get("status_label"), dict) else raw.get("status"),
            model=(raw.get("model") or {}).get("name") if isinstance(raw.get("model"), dict) else None,
            manufacturer=((raw.get("model") or {}).get("manufacturer") or {}).get("name")
            if isinstance((raw.get("model") or {}).get("manufacturer"), dict)
            else None,
            notes=raw.get("notes"),
        )
