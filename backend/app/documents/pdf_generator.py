from datetime import datetime
from pathlib import Path

from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas

from app.schemas.assets import Asset


class DisposalPdfGenerator:
    def generate_asset_pdf(self, asset: Asset, output_path: Path) -> None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        c = canvas.Canvas(str(output_path), pagesize=LETTER)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 750, "SnipeOps Disposal Record (v1)")
        c.setFont("Helvetica", 11)

        rows = [
            ("Generated Date", datetime.utcnow().isoformat()),
            ("Asset Tag", asset.asset_tag),
            ("Asset Name", asset.name or "-"),
            ("Serial", asset.serial or "-"),
            ("Assigned User", asset.assigned_user or "-"),
            ("Location", asset.location or "-"),
            ("Status", asset.status or "-"),
            ("Model", asset.model or "-"),
        ]

        y = 710
        for label, value in rows:
            c.drawString(72, y, f"{label}: {value}")
            y -= 24

        c.save()
