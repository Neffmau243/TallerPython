from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.metodo_pago import MetodoPago
from app.repositories.base import BaseRepository


class MetodoPagoRepository(BaseRepository[MetodoPago]):
    def __init__(self) -> None:
        super().__init__(MetodoPago, "id_metodo")

    async def get_by_nombre(self, db: AsyncSession, nombre: str) -> MetodoPago | None:
        result = await db.execute(select(MetodoPago).where(MetodoPago.nombre == nombre.lower()))
        return result.scalars().first()


metodo_pago_repository = MetodoPagoRepository()
