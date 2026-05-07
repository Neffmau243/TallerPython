from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PagoBase(BaseModel):
    id_servicio: int
    monto: Decimal = Field(..., gt=0, max_digits=12, decimal_places=2)
    id_metodo_pago: int
    notas: str | None = None


class PagoCreate(PagoBase):
    pass


class PagoUpdate(BaseModel):
    monto: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    id_metodo_pago: int | None = None
    notas: str | None = None


class PagoRead(PagoBase):
    model_config = ConfigDict(from_attributes=True)

    id_pago: int
    fecha_pago: datetime
