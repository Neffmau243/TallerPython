from app.mappers.base import dto_to_model_data
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate


def usuario_create_to_model_data(dto: UsuarioCreate) -> dict:
    return dto_to_model_data(dto)


def usuario_update_to_model_data(dto: UsuarioUpdate) -> dict:
    return dto_to_model_data(dto, exclude_unset=True)
