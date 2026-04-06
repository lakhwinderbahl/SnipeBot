from pathlib import Path

from app.core.config import get_settings


class FileStorage:
    def __init__(self) -> None:
        self.base_dir = get_settings().output_dir
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def safe_path(self, filename: str) -> Path:
        clean = filename.replace("..", "").replace("/", "_")
        return self.base_dir / clean
