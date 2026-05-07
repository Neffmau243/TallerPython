from collections.abc import Iterable

from fastapi import Depends, HTTPException, status

from app.config.auth import get_current_active_user
from app.models.usuario import Usuario


def require_roles(allowed_roles: Iterable[str]):
    allowed = set(allowed_roles)

    async def dependency(current_user: Usuario = Depends(get_current_active_user)) -> Usuario:
        if current_user.rol not in allowed:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tienes permisos para realizar esta accion",
            )
        return current_user

    return dependency
