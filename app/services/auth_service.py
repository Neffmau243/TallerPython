from sqlalchemy.ext.asyncio import AsyncSession

from app.config.jwt import create_access_token
from app.config.passwords import verify_password
from app.models.enums import EstadoUsuario
from app.models.usuario import Usuario
from app.repositories import usuario_repository
from app.schemas.auth import TokenResponse
from app.schemas.usuario import UsuarioRead
from app.services.exceptions import AuthenticationError


class AuthService:
    async def authenticate(
        self,
        db: AsyncSession,
        *,
        email: str,
        password: str,
    ) -> Usuario:
        usuario = await usuario_repository.get_by_email(db, email)
        if usuario is None:
            raise AuthenticationError("Email o contrasena incorrectos")

        if not verify_password(password, usuario.contrasena_hash):
            raise AuthenticationError("Email o contrasena incorrectos")

        if usuario.estado != EstadoUsuario.ACTIVO.value:
            raise AuthenticationError("Usuario inactivo")

        return usuario

    async def login(
        self,
        db: AsyncSession,
        *,
        email: str,
        password: str,
    ) -> TokenResponse:
        usuario = await self.authenticate(db, email=email, password=password)
        token = create_access_token(
            subject=str(usuario.id_usuario),
            claims={
                "email": usuario.email,
                "rol": usuario.rol,
            },
        )
        return TokenResponse(
            access_token=token,
            user=UsuarioRead.model_validate(usuario),
        )


auth_service = AuthService()
