from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.vehiculo import Vehiculo
from app.repositories.base import BaseRepository


class VehiculoRepository(BaseRepository[Vehiculo]):
    def __init__(self) -> None:
        super().__init__(Vehiculo, "id_vehiculo")

    async def get_by_placa(self, db: AsyncSession, placa: str) -> Vehiculo | None:
        result = await db.execute(select(Vehiculo).where(Vehiculo.placa == placa.upper()))
        return result.scalars().first()

    async def list_by_cliente(
        self,
        db: AsyncSession,
        id_cliente: int,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Vehiculo]:
        result = await db.execute(
            select(Vehiculo).where(Vehiculo.id_cliente == id_cliente).offset(offset).limit(limit)
        )
        return list(result.scalars().all())


vehiculo_repository = VehiculoRepository()
