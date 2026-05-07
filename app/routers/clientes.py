from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.authorization import require_roles
from app.core.database import get_db
from app.models.enums import EstadoCliente, RolUsuario
from app.models.usuario import Usuario
from app.routers.errors import service_error_to_http_exception
from app.routers.pagination import PaginationParams, get_pagination_params
from app.schemas.cliente import ClienteCreate, ClienteRead, ClienteUpdate
from app.schemas.vehiculo import VehiculoRead
from app.services import cliente_service, vehiculo_service
from app.services.exceptions import ServiceError


router = APIRouter(prefix="/clientes", tags=["clientes"])
admin_or_recepcion = require_roles([RolUsuario.ADMIN.value, RolUsuario.RECEPCIONISTA.value])


@router.post("/", response_model=ClienteRead, status_code=status.HTTP_201_CREATED)
async def create_cliente(
    dto: ClienteCreate,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> ClienteRead:
    try:
        cliente = await cliente_service.create_cliente(db, dto)
        return ClienteRead.model_validate(cliente)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.get("/", response_model=list[ClienteRead])
async def list_clientes(
    estado: EstadoCliente | None = None,
    pagination: PaginationParams = Depends(get_pagination_params),
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> list[ClienteRead]:
    clientes = await cliente_service.list_clientes(
        db,
        estado=estado,
        offset=pagination.offset,
        limit=pagination.per_page,
    )
    return [ClienteRead.model_validate(cliente) for cliente in clientes]


@router.get("/{id_cliente}/vehiculos", response_model=list[VehiculoRead])
async def list_vehiculos_cliente(
    id_cliente: int,
    pagination: PaginationParams = Depends(get_pagination_params),
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> list[VehiculoRead]:
    try:
        await cliente_service.get_cliente(db, id_cliente)
        vehiculos = await vehiculo_service.list_vehiculos(
            db,
            id_cliente=id_cliente,
            offset=pagination.offset,
            limit=pagination.per_page,
        )
        return [VehiculoRead.model_validate(vehiculo) for vehiculo in vehiculos]
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.patch("/{id_cliente}", response_model=ClienteRead)
async def update_cliente(
    id_cliente: int,
    dto: ClienteUpdate,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> ClienteRead:
    try:
        cliente = await cliente_service.update_cliente(db, id_cliente, dto)
        return ClienteRead.model_validate(cliente)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.patch("/{id_cliente}/desactivar", response_model=ClienteRead)
async def desactivar_cliente(
    id_cliente: int,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> ClienteRead:
    try:
        cliente = await cliente_service.desactivar_cliente(db, id_cliente)
        return ClienteRead.model_validate(cliente)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.patch("/{id_cliente}/activar", response_model=ClienteRead)
async def activar_cliente(
    id_cliente: int,
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(admin_or_recepcion),
) -> ClienteRead:
    try:
        cliente = await cliente_service.activar_cliente(db, id_cliente)
        return ClienteRead.model_validate(cliente)
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)
