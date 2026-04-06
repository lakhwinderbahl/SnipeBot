from enum import StrEnum


class Role(StrEnum):
    ADMIN = "admin"
    TECHNICIAN = "technician"
    MANAGER = "manager"


PERMISSIONS: dict[Role, set[str]] = {
    Role.MANAGER: {"dashboard:read", "assets:read", "reports:read", "audit:read"},
    Role.TECHNICIAN: {
        "dashboard:read",
        "assets:read",
        "reports:read",
        "disposal:generate",
        "audit:read",
    },
    Role.ADMIN: {
        "dashboard:read",
        "assets:read",
        "reports:read",
        "disposal:generate",
        "audit:read",
        "settings:read",
    },
}
