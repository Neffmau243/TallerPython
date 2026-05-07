from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.authorization import require_roles
from app.core.database import get_db
from app.models.enums import RolUsuario
from app.models.usuario import Usuario
from app.routers.errors import service_error_to_http_exception
from app.routers.pagination import PaginationParams, get_pagination_params
from app.schemas.vehiculo import VehiculoCreate, VehiculoRead, VehiculoUpdate
from app.services import vehiculo_service
from app.services.exceptions import ServiceError


router = APIRouter(prefix="/vehiculos", tags=["vehiculos"])
admin_or_recepcion = require_roles([RolUsuario.ADMIN.value, RolUsuario.RECEPCIONISTA.value])


@router.post("/", response_model=VehiculoRead, status_code=status.HTTP_201_CREATED)
async def create_vehiculo(
    dto: VehiculoCreate,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> VehiculoRead:
    try:
        vehiculo = await vehiculo_service.create_vehiculo(db, dto)
        return VehiculoRead.model_validate(vehiculo)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.get("/", response_model=list[VehiculoRead])
async def list_vehiculos(
    id_cliente: int | None = None,
    pagination: PaginationParams = Depends(get_pagination_params),
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> list[VehiculoRead]:
    vehiculos = await vehiculo_service.list_vehiculos(
        db,
        id_cliente=id_cliente,
        offset=pagination.offset,
        limit=pagination.per_page,
    )
    return [VehiculoRead.model_validate(vehiculo) for vehiculo in vehiculos]


@router.patch("/{id_vehiculo}", response_model=VehiculoRead)
async def update_vehiculo(
    id_vehiculo: int,
    dto: VehiculoUpdate,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> VehiculoRead:
    try:
        vehiculo = await vehiculo_service.update_vehiculo(db, id_vehiculo, dto)
        return VehiculoRead.model_validate(vehiculo)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)
