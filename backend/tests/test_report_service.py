from app.services.report_service import ReportService


class FakeClient:
    def get_assets_paginated(self, *, offset: int = 0, limit: int = 500):
        return {
            "rows": [
                {"asset_tag": "A1", "serial": None, "location": None, "status_label": {"name": "Assigned"}},
                {"asset_tag": "A2", "serial": "S2", "location": {"name": "HQ"}, "assigned_to": {"name": "Sam"}, "status_label": {"name": "Ready"}},
            ]
        }


def test_incomplete_report() -> None:
    service = ReportService(client=FakeClient())
    report = service.incomplete()
    assert report.total == 1
    assert report.items[0].asset_tag == "A1"
