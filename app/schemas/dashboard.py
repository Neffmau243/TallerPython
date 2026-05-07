from decimal import Decimal

from pydantic import BaseModel

from app.schemas.servicio import ServicioRead


class DashboardSummary(BaseModel):
    total_clientes: int
    total_vehiculos: int
    servicios_pendientes: int
    servicios_en_proceso: int
    servicios_completados: int
    pagos_mes: Decimal
    servicios_recientes: list[ServicioRead]
