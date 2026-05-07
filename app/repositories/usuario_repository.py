from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.usuario import Usuario
from app.repositories.base import BaseRepository


class UsuarioRepository(BaseRepository[Usuario]):
    def __init__(self) -> None:
        super().__init__(Usuario, "id_usuario")

    async def get_by_email(self, db: AsyncSession, email: str) -> Usuario | None:
        result = await db.execute(select(Usuario).where(Usuario.email == email))
        return result.scalars().first()


usuario_repository = UsuarioRepository()
