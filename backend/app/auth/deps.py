from dataclasses import dataclass

from fastapi import Depends, Header

from app.auth.roles import PERMISSIONS, Role
from app.core.config import get_settings
from app.core.exceptions import AuthorizationError


@dataclass
class CurrentUser:
    username: str
    role: Role


def get_current_user(
    user_header: str | None = Header(default=None, alias="X-User"),
    role_header: str | None = Header(default=None, alias="X-Role"),
) -> CurrentUser:
    _ = get_settings()
    if not user_header:
        raise AuthorizationError("Missing user identity header")

    try:
        role = Role(role_header or Role.MANAGER.value)
    except ValueError as exc:
        raise AuthorizationError("Invalid role") from exc

    return CurrentUser(username=user_header, role=role)


def require_permission(permission: str):
    def dependency(user: CurrentUser = Depends(get_current_user)) -> CurrentUser:
        if permission not in PERMISSIONS.get(user.role, set()):
            raise AuthorizationError(f"Permission '{permission}' required")
        return user

    return dependency
