from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr

from app.models.enums import EstadoUsuario, RolUsuario


class UsuarioBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    rol: RolUsuario = RolUsuario.RECEPCIONISTA
    estado: EstadoUsuario = EstadoUsuario.ACTIVO


class UsuarioCreate(UsuarioBase):
    contrasena: SecretStr = Field(..., min_length=8, max_length=128)


class UsuarioUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=2, max_length=120)
    email: EmailStr | None = None
    contrasena: SecretStr | None = Field(default=None, min_length=8, max_length=128)
    rol: RolUsuario | None = None
    estado: EstadoUsuario | None = None


class UsuarioRead(UsuarioBase):
    model_config = ConfigDict(from_attributes=True)

    id_usuario: int


class UsuarioInDB(UsuarioRead):
    contrasena_hash: str
