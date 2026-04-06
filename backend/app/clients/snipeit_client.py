from typing import Any

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import get_settings
from app.core.exceptions import ExternalServiceError, NotFoundError


class SnipeITClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.settings.snipeit_token}",
            "Accept": "application/json",
        }

    @retry(wait=wait_exponential(multiplier=0.5), stop=stop_after_attempt(3), reraise=True)
    def _get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.settings.snipeit_base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            with httpx.Client(timeout=self.settings.snipeit_timeout_seconds) as client:
                response = client.get(url, headers=self._headers(), params=params)
            if response.status_code == 404:
                raise NotFoundError("Asset not found")
            response.raise_for_status()
            return response.json()
        except NotFoundError:
            raise
        except Exception as exc:
            raise ExternalServiceError(str(exc)) from exc

    def ping(self) -> bool:
        self._get("statuslabels", params={"limit": 1})
        return True

    def get_asset_by_tag(self, asset_tag: str) -> dict[str, Any]:
        data = self._get("hardware", params={"search": asset_tag, "limit": 50})
        for row in data.get("rows", []):
            if (row.get("asset_tag") or "").upper() == asset_tag.upper():
                return row
        raise NotFoundError(f"Asset '{asset_tag}' not found")

    def search_assets(self, *, search: str | None, location: str | None, status: str | None, model: str | None, offset: int, limit: int) -> dict[str, Any]:
        params = {"search": search, "offset": offset, "limit": limit}
        data = self._get("hardware", params=params)
        rows = data.get("rows", [])

        def match(row: dict[str, Any]) -> bool:
            checks = [
                (not location) or ((row.get("location") or {}).get("name", "").lower() == location.lower()),
                (not status) or ((row.get("status_label") or {}).get("name", "").lower() == status.lower()),
                (not model) or ((row.get("model") or {}).get("name", "").lower() == model.lower()),
            ]
            return all(checks)

        filtered = [r for r in rows if match(r)]
        return {"total": data.get("total", len(filtered)), "rows": filtered}

    def get_assets_paginated(self, *, offset: int = 0, limit: int = 50) -> dict[str, Any]:
        return self._get("hardware", params={"offset": offset, "limit": limit})

    def get_assets_by_status(self, status: str, *, limit: int = 200) -> list[dict[str, Any]]:
        data = self._get("hardware", params={"search": "", "limit": limit})
        return [row for row in data.get("rows", []) if ((row.get("status_label") or {}).get("name", "").lower() == status.lower())]

    def get_assets_by_location(self, location: str, *, limit: int = 200) -> list[dict[str, Any]]:
        data = self._get("hardware", params={"search": "", "limit": limit})
        return [row for row in data.get("rows", []) if ((row.get("location") or {}).get("name", "").lower() == location.lower())]
