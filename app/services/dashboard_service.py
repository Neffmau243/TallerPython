from datetime import datetime, time
from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enums import EstadoServicio
from app.repositories import (
    cliente_repository,
    pago_repository,
    servicio_repository,
    vehiculo_repository,
)
from app.schemas.dashboard import DashboardSummary
from app.schemas.servicio import ServicioRead


class DashboardService:
    async def get_summary(self, db: AsyncSession) -> DashboardSummary:
        today = datetime.now()
        month_start = datetime.combine(today.date().replace(day=1), time.min)
        month_end = datetime.combine(today.date(), time.max)

        recent_services = await servicio_repository.list_recent(db, limit=8)

        return DashboardSummary(
            total_clientes=await cliente_repository.count(db),
            total_vehiculos=await vehiculo_repository.count(db),
            servicios_pendientes=await servicio_repository.count_by_estado(
                db,
                EstadoServicio.PENDIENTE,
            ),
            servicios_en_proceso=await servicio_repository.count_by_estado(
                db,
                EstadoServicio.EN_PROCESO,
            ),
            servicios_completados=await servicio_repository.count_by_estado(
                db,
                EstadoServicio.COMPLETADO,
            ),
            pagos_mes=Decimal(
                await pago_repository.get_total_between(
                    db,
                    fecha_desde=month_start,
                    fecha_hasta=month_end,
                )
            ),
            servicios_recientes=[
                ServicioRead.model_validate(servicio) for servicio in recent_services
            ],
        )


dashboard_service = DashboardService()
