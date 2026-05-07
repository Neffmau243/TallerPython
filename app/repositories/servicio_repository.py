from typing import Any
from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.cliente import Cliente
from app.models.enums import EstadoServicio
from app.models.pago import Pago
from app.models.servicio import Servicio
from app.models.vehiculo import Vehiculo
from app.repositories.base import BaseRepository


class ServicioRepository(BaseRepository[Servicio]):
    def __init__(self) -> None:
        super().__init__(Servicio, "id_servicio")

    async def list_by_vehiculo(self, db: AsyncSession, id_vehiculo: int) -> list[Servicio]:
        result = await db.execute(select(Servicio).where(Servicio.id_vehiculo == id_vehiculo))
        return list(result.scalars().all())

    async def list_by_estado(self, db: AsyncSession, estado: EstadoServicio | str) -> list[Servicio]:
        estado_value = estado.value if isinstance(estado, EstadoServicio) else estado
        result = await db.execute(select(Servicio).where(Servicio.estado == estado_value))
        return list(result.scalars().all())

    async def list_active(
        self,
        db: AsyncSession,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Servicio]:
        result = await db.execute(
            select(Servicio)
            .where(
                Servicio.estado.in_(
                    [
                        EstadoServicio.PENDIENTE.value,
                        EstadoServicio.EN_PROCESO.value,
                    ]
                )
            )
            .order_by(Servicio.fecha_ingreso.desc())
            .offset(offset)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def count_by_estado(self, db: AsyncSession, estado: EstadoServicio | str) -> int:
        estado_value = estado.value if isinstance(estado, EstadoServicio) else estado
        result = await db.execute(
            select(func.count()).select_from(Servicio).where(Servicio.estado == estado_value)
        )
        return int(result.scalar_one())

    async def list_recent(
        self,
        db: AsyncSession,
        *,
        offset: int = 0,
        limit: int = 10,
    ) -> list[Servicio]:
        result = await db.execute(
            select(Servicio).order_by(Servicio.fecha_ingreso.desc()).offset(offset).limit(limit)
        )
        return list(result.scalars().all())

    async def get_by_vehicle_and_description(
        self,
        db: AsyncSession,
        *,
        id_vehiculo: int,
        descripcion_trabajo: str,
    ) -> Servicio | None:
        result = await db.execute(
            select(Servicio).where(
                Servicio.id_vehiculo == id_vehiculo,
                Servicio.descripcion_trabajo == descripcion_trabajo,
            )
        )
        return result.scalars().first()

    async def list_historial(
        self,
        db: AsyncSession,
        *,
        id_cliente: int | None = None,
        id_vehiculo: int | None = None,
        fecha_desde: datetime | None = None,
        fecha_hasta: datetime | None = None,
    ) -> list[dict[str, Any]]:
        total_pagado = func.coalesce(func.sum(Pago.monto), 0).label("total_pagado")
        statement = (
            select(
                Servicio.id_servicio,
                Servicio.descripcion_trabajo,
                Servicio.fecha_ingreso,
                Servicio.fecha_estimada_entrega,
                Servicio.estado,
                Vehiculo.id_vehiculo,
                Vehiculo.placa,
                Vehiculo.marca,
                Vehiculo.modelo,
                Vehiculo.anio,
                Vehiculo.color,
                Cliente.id_cliente,
                Cliente.nombre_completo.label("nombre_cliente"),
                Cliente.telefono.label("telefono_cliente"),
                Cliente.email.label("email_cliente"),
                total_pagado,
            )
            .join(Vehiculo, Servicio.id_vehiculo == Vehiculo.id_vehiculo)
            .join(Cliente, Vehiculo.id_cliente == Cliente.id_cliente)
            .outerjoin(Pago, Pago.id_servicio == Servicio.id_servicio)
            .where(Servicio.estado == EstadoServicio.COMPLETADO.value)
        )

        if id_cliente is not None:
            statement = statement.where(Cliente.id_cliente == id_cliente)
        if id_vehiculo is not None:
            statement = statement.where(Vehiculo.id_vehiculo == id_vehiculo)
        if fecha_desde is not None:
            statement = statement.where(Servicio.fecha_ingreso >= fecha_desde)
        if fecha_hasta is not None:
            statement = statement.where(Servicio.fecha_ingreso <= fecha_hasta)

        statement = statement.group_by(
            Servicio.id_servicio,
            Servicio.descripcion_trabajo,
            Servicio.fecha_ingreso,
            Servicio.fecha_estimada_entrega,
            Servicio.estado,
            Vehiculo.id_vehiculo,
            Vehiculo.placa,
            Vehiculo.marca,
            Vehiculo.modelo,
            Vehiculo.anio,
            Vehiculo.color,
            Cliente.id_cliente,
            Cliente.nombre_completo,
            Cliente.telefono,
            Cliente.email,
        ).order_by(Servicio.fecha_ingreso.desc())

        result = await db.execute(statement)
        return [dict(row) for row in result.mappings().all()]


servicio_repository = ServicioRepository()
