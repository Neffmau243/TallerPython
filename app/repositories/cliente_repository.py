from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enums import EstadoCliente
from app.models.cliente import Cliente
from app.repositories.base import BaseRepository


class ClienteRepository(BaseRepository[Cliente]):
    def __init__(self) -> None:
        super().__init__(Cliente, "id_cliente")

    async def get_by_email(self, db: AsyncSession, email: str) -> Cliente | None:
        result = await db.execute(select(Cliente).where(Cliente.email == email))
        return result.scalars().first()

    async def list_with_filters(
        self,
        db: AsyncSession,
        *,
        estado: EstadoCliente | str | None = None,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Cliente]:
        statement = select(Cliente).offset(offset).limit(limit)

        if estado is not None:
            estado_value = estado.value if isinstance(estado, EstadoCliente) else estado
            statement = statement.where(Cliente.estado == estado_value)

        result = await db.execute(statement)
        return list(result.scalars().all())


cliente_repository = ClienteRepository()
