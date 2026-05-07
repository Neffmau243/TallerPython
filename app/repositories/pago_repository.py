from decimal import Decimal
from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.pago import Pago
from app.repositories.base import BaseRepository


class PagoRepository(BaseRepository[Pago]):
    def __init__(self) -> None:
        super().__init__(Pago, "id_pago")

    async def list_by_servicio(self, db: AsyncSession, id_servicio: int) -> list[Pago]:
        result = await db.execute(select(Pago).where(Pago.id_servicio == id_servicio))
        return list(result.scalars().all())

    async def list_with_filters(
        self,
        db: AsyncSession,
        *,
        fecha_desde: datetime | None = None,
        fecha_hasta: datetime | None = None,
        id_metodo_pago: int | None = None,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Pago]:
        statement = select(Pago).order_by(Pago.fecha_pago.desc()).offset(offset).limit(limit)

        if fecha_desde is not None:
            statement = statement.where(Pago.fecha_pago >= fecha_desde)
        if fecha_hasta is not None:
            statement = statement.where(Pago.fecha_pago <= fecha_hasta)
        if id_metodo_pago is not None:
            statement = statement.where(Pago.id_metodo_pago == id_metodo_pago)

        result = await db.execute(statement)
        return list(result.scalars().all())

    async def get_total_by_servicio(self, db: AsyncSession, id_servicio: int) -> Decimal:
        result = await db.execute(
            select(func.coalesce(func.sum(Pago.monto), 0)).where(Pago.id_servicio == id_servicio)
        )
        return Decimal(result.scalar_one())

    async def get_total_between(
        self,
        db: AsyncSession,
        *,
        fecha_desde: datetime,
        fecha_hasta: datetime,
    ) -> Decimal:
        result = await db.execute(
            select(func.coalesce(func.sum(Pago.monto), 0)).where(
                Pago.fecha_pago >= fecha_desde,
                Pago.fecha_pago <= fecha_hasta,
            )
        )
        return Decimal(result.scalar_one())

    async def get_by_service_method_amount(
        self,
        db: AsyncSession,
        *,
        id_servicio: int,
        id_metodo_pago: int,
        monto: Decimal,
    ) -> Pago | None:
        result = await db.execute(
            select(Pago).where(
                Pago.id_servicio == id_servicio,
                Pago.id_metodo_pago == id_metodo_pago,
                Pago.monto == monto,
            )
        )
        return result.scalars().first()


pago_repository = PagoRepository()
