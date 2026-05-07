from sqlalchemy.ext.asyncio import AsyncSession

from app.config.passwords import get_password_hash
from app.mappers import usuario_create_to_model_data, usuario_update_to_model_data
from app.models.usuario import Usuario
from app.repositories import usuario_repository
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate
from app.services.exceptions import ConflictError, NotFoundError


class UsuarioService:
    async def create_usuario(self, db: AsyncSession, dto: UsuarioCreate) -> Usuario:
        existing = await usuario_repository.get_by_email(db, str(dto.email))
        if existing:
            raise ConflictError("Ya existe un usuario con ese email")

        data = usuario_create_to_model_data(dto)
        password = data.pop("contrasena")
        data["contrasena_hash"] = get_password_hash(password)
        return await usuario_repository.create(db, data)

    async def update_usuario(
        self,
        db: AsyncSession,
        id_usuario: int,
        dto: UsuarioUpdate,
    ) -> Usuario:
        usuario = await usuario_repository.get_by_id(db, id_usuario)
        if usuario is None:
            raise NotFoundError("Usuario no encontrado")

        data = usuario_update_to_model_data(dto)
        password = data.pop("contrasena", None)
        if password:
            data["contrasena_hash"] = get_password_hash(password)

        if email := data.get("email"):
            existing = await usuario_repository.get_by_email(db, email)
            if existing and existing.id_usuario != id_usuario:
                raise ConflictError("Ya existe un usuario con ese email")

        return await usuario_repository.update(db, usuario, data)


usuario_service = UsuarioService()
