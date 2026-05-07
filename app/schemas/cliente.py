from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models.enums import EstadoCliente


class ClienteBase(BaseModel):
    nombre_completo: str = Field(..., min_length=2, max_length=150)
    telefono: str | None = Field(default=None, max_length=30)
    email: EmailStr | None = None


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    nombre_completo: str | None = Field(default=None, min_length=2, max_length=150)
    telefono: str | None = Field(default=None, max_length=30)
    email: EmailStr | None = None
    estado: EstadoCliente | None = None


class ClienteEstadoUpdate(BaseModel):
    estado: EstadoCliente


class ClienteRead(ClienteBase):
    model_config = ConfigDict(from_attributes=True)

    id_cliente: int
    estado: EstadoCliente
    fecha_registro: datetime
