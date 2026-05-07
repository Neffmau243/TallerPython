from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr

from app.models.enums import EstadoServicio


class HistorialServicioRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_servicio: int
    descripcion_trabajo: str
    fecha_ingreso: datetime
    fecha_estimada_entrega: datetime | None
    estado: EstadoServicio = EstadoServicio.COMPLETADO

    id_vehiculo: int
    placa: str
    marca: str
    modelo: str
    anio: int
    color: str | None

    id_cliente: int
    nombre_cliente: str
    telefono_cliente: str | None
    email_cliente: EmailStr | None

    total_pagado: Decimal
