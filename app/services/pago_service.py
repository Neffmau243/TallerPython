from datetime import datetime

from sqlalchemy.ext.asyncio import AsyncSession

from app.mappers import pago_create_to_model_data
from app.models.pago import Pago
from app.repositories import metodo_pago_repository, pago_repository, servicio_repository
from app.schemas.pago import PagoCreate
from app.services.exceptions import NotFoundError


class PagoService:
    async def list_pagos(
        self,
        db: AsyncSession,
        *,
        fecha_desde: datetime | None = None,
        fecha_hasta: datetime | None = None,
        id_metodo_pago: int | None = None,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Pago]:
        if id_metodo_pago is not None:
            metodo_pago = await metodo_pago_repository.get_by_id(db, id_metodo_pago)
            if metodo_pago is None:
                raise NotFoundError("Metodo de pago no encontrado")

        return await pago_repository.list_with_filters(
            db,
            fecha_desde=fecha_desde,
            fecha_hasta=fecha_hasta,
            id_metodo_pago=id_metodo_pago,
            offset=offset,
            limit=limit,
        )

    async def registrar_pago(self, db: AsyncSession, dto: PagoCreate) -> Pago:
        servicio = await servicio_repository.get_by_id(db, dto.id_servicio)
        if servicio is None:
            raise NotFoundError("Servicio no encontrado")

        metodo_pago = await metodo_pago_repository.get_by_id(db, dto.id_metodo_pago)
        if metodo_pago is None:
            raise NotFoundError("Metodo de pago no encontrado")

        return await pago_repository.create(db, pago_create_to_model_data(dto))

    async def list_pagos_servicio(self, db: AsyncSession, id_servicio: int) -> list[Pago]:
        servicio = await servicio_repository.get_by_id(db, id_servicio)
        if servicio is None:
            raise NotFoundError("Servicio no encontrado")
        return await pago_repository.list_by_servicio(db, id_servicio)


pago_service = PagoService()
