from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import EstadoServicio


class ServicioBase(BaseModel):
    id_vehiculo: int
    descripcion_trabajo: str = Field(..., min_length=3)
    fecha_estimada_entrega: datetime | None = None
    estado: EstadoServicio = EstadoServicio.PENDIENTE
    id_usuario: int


class ServicioCreate(ServicioBase):
    pass


class OrdenMantenimientoCreate(BaseModel):
    id_vehiculo: int
    descripcion_trabajo: str = Field(..., min_length=3)
    fecha_estimada_entrega: datetime | None = None


class ServicioUpdate(BaseModel):
    id_vehiculo: int | None = None
    descripcion_trabajo: str | None = Field(default=None, min_length=3)
    fecha_estimada_entrega: datetime | None = None
    estado: EstadoServicio | None = None
    id_usuario: int | None = None


class ServicioEstadoUpdate(BaseModel):
    estado: EstadoServicio


class ServicioRead(ServicioBase):
    model_config = ConfigDict(from_attributes=True)

    id_servicio: int
    fecha_ingreso: datetime
