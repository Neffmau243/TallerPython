from datetime import datetime

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.authorization import require_roles
from app.core.database import get_db
from app.models.enums import RolUsuario
from app.models.usuario import Usuario
from app.routers.errors import service_error_to_http_exception
from app.routers.pagination import PaginationParams, get_pagination_params
from app.schemas.pago import PagoCreate, PagoRead
from app.services import pago_service
from app.services.exceptions import ServiceError


router = APIRouter(prefix="/pagos", tags=["pagos"])
payment_roles = require_roles([RolUsuario.ADMIN.value, RolUsuario.RECEPCIONISTA.value])


@router.post("/", response_model=PagoRead, status_code=status.HTTP_201_CREATED)
async def registrar_pago(
    dto: PagoCreate,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(payment_roles),
) -> PagoRead:
    try:
        pago = await pago_service.registrar_pago(db, dto)
        return PagoRead.model_validate(pago)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.get("/", response_model=list[PagoRead])
async def list_pagos(
    fecha_desde: datetime | None = Query(default=None),
    fecha_hasta: datetime | None = Query(default=None),
    id_metodo_pago: int | None = None,
    pagination: PaginationParams = Depends(get_pagination_params),
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(payment_roles),
) -> list[PagoRead]:
    try:
        pagos = await pago_service.list_pagos(
            db,
            fecha_desde=fecha_desde,
            fecha_hasta=fecha_hasta,
            id_metodo_pago=id_metodo_pago,
            offset=pagination.offset,
            limit=pagination.per_page,
        )
        return [PagoRead.model_validate(pago) for pago in pagos]
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.get("/servicio/{id_servicio}", response_model=list[PagoRead])
async def list_pagos_servicio(
    id_servicio: int,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(payment_roles),
) -> list[PagoRead]:
    try:
        pagos = await pago_service.list_pagos_servicio(db, id_servicio)
        return [PagoRead.model_validate(pago) for pago in pagos]
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)
