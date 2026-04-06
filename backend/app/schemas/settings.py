from pydantic import BaseModel


class SettingsStatusResponse(BaseModel):
    environment: str
    app_version: str
    snipeit_base_url: str
    output_dir: str
    roles: dict[str, list[str]]
