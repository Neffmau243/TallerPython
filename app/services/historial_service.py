from datetime import datetime
from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories import servicio_repository
from app.schemas.historial import HistorialServicioRead


class HistorialService:
    async def list_historial(
        self,
        db: AsyncSession,
        *,
        id_cliente: int | None = None,
        id_vehiculo: int | None = None,
        fecha_desde: datetime | None = None,
        fecha_hasta: datetime | None = None,
    ) -> list[HistorialServicioRead]:
        rows = await servicio_repository.list_historial(
            db,
            id_cliente=id_cliente,
            id_vehiculo=id_vehiculo,
            fecha_desde=fecha_desde,
            fecha_hasta=fecha_hasta,
        )
        return [
            HistorialServicioRead.model_validate(
                {**row, "total_pagado": Decimal(row["total_pagado"])}
            )
            for row in rows
        ]


historial_service = HistorialService()
