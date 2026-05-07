from pydantic import BaseModel, ConfigDict, Field, field_validator


class MetodoPagoBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=60)

    @field_validator("nombre")
    @classmethod
    def normalize_nombre(cls, value: str) -> str:
        return value.strip().lower()


class MetodoPagoCreate(MetodoPagoBase):
    pass


class MetodoPagoUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=2, max_length=60)

    @field_validator("nombre")
    @classmethod
    def normalize_nombre(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return value.strip().lower()


class MetodoPagoRead(MetodoPagoBase):
    model_config = ConfigDict(from_attributes=True)

    id_metodo: int
