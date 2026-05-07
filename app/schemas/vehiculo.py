from pydantic import BaseModel, ConfigDict, Field, field_validator


class VehiculoBase(BaseModel):
    placa: str = Field(..., min_length=5, max_length=20)
    marca: str = Field(..., min_length=1, max_length=80)
    modelo: str = Field(..., min_length=1, max_length=80)
    anio: int = Field(..., ge=1900, le=2100)
    color: str | None = Field(default=None, max_length=50)
    id_cliente: int

    @field_validator("placa")
    @classmethod
    def normalize_placa(cls, value: str) -> str:
        return value.strip().upper()


class VehiculoCreate(VehiculoBase):
    pass


class VehiculoUpdate(BaseModel):
    placa: str | None = Field(default=None, min_length=5, max_length=20)
    marca: str | None = Field(default=None, min_length=1, max_length=80)
    modelo: str | None = Field(default=None, min_length=1, max_length=80)
    anio: int | None = Field(default=None, ge=1900, le=2100)
    color: str | None = Field(default=None, max_length=50)
    id_cliente: int | None = None

    @field_validator("placa")
    @classmethod
    def normalize_placa(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return value.strip().upper()


class VehiculoRead(VehiculoBase):
    model_config = ConfigDict(from_attributes=True)

    id_vehiculo: int
