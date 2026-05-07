from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.auth import get_current_active_user
from app.core.database import get_db
from app.models.usuario import Usuario
from app.schemas.historial import HistorialServicioRead
from app.services import historial_service


router = APIRouter(prefix="/historial", tags=["historial"])


@router.get("/", response_model=list[HistorialServicioRead])
async def list_historial(
    id_cliente: int | None = None,
    id_vehiculo: int | None = None,
    fecha_desde: datetime | None = Query(default=None),
    fecha_hasta: datetime | None = Query(default=None),
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(get_current_active_user),
) -> list[HistorialServicioRead]:
    return await historial_service.list_historial(
        db,
        id_cliente=id_cliente,
        id_vehiculo=id_vehiculo,
        fecha_desde=fecha_desde,
        fecha_hasta=fecha_hasta,
    )
