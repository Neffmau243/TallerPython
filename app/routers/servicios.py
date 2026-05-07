from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.authorization import require_roles
from app.core.database import get_db
from app.models.enums import RolUsuario
from app.models.usuario import Usuario
from app.routers.errors import service_error_to_http_exception
from app.routers.pagination import PaginationParams, get_pagination_params
from app.schemas.servicio import (
    OrdenMantenimientoCreate,
    ServicioEstadoUpdate,
    ServicioRead,
)
from app.services import servicio_service
from app.services.exceptions import ServiceError


router = APIRouter(prefix="/servicios", tags=["servicios"])
service_roles = require_roles(
    [RolUsuario.ADMIN.value, RolUsuario.RECEPCIONISTA.value, RolUsuario.MECANICO.value]
)


@router.post("/", response_model=ServicioRead, status_code=status.HTTP_201_CREATED)
async def crear_orden_mantenimiento(
    dto: OrdenMantenimientoCreate,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(service_roles),
) -> ServicioRead:
    try:
        servicio = await servicio_service.crear_orden_mantenimiento(db, dto, current_user)
        return ServicioRead.model_validate(servicio)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.get("/recientes", response_model=list[ServicioRead])
async def list_servicios_recientes(
    pagination: PaginationParams = Depends(get_pagination_params),
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(service_roles),
) -> list[ServicioRead]:
    servicios = await servicio_service.list_servicios_recientes(
        db,
        offset=pagination.offset,
        limit=pagination.per_page,
    )
    return [ServicioRead.model_validate(servicio) for servicio in servicios]


@router.get("/activos", response_model=list[ServicioRead])
async def list_ordenes_activas(
    pagination: PaginationParams = Depends(get_pagination_params),
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(service_roles),
) -> list[ServicioRead]:
    servicios = await servicio_service.list_ordenes_activas(
        db,
        offset=pagination.offset,
        limit=pagination.per_page,
    )
    return [ServicioRead.model_validate(servicio) for servicio in servicios]


@router.patch("/{id_servicio}/estado", response_model=ServicioRead)
async def actualizar_estado_servicio(
    id_servicio: int,
    dto: ServicioEstadoUpdate,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(service_roles),
) -> ServicioRead:
    try:
        servicio = await servicio_service.actualizar_estado(db, id_servicio, dto)
        return ServicioRead.model_validate(servicio)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)
