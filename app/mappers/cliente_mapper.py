from app.mappers.base import dto_to_model_data
from app.schemas.cliente import ClienteCreate, ClienteUpdate


def cliente_create_to_model_data(dto: ClienteCreate) -> dict:
    return dto_to_model_data(dto, exclude_none=True)


def cliente_update_to_model_data(dto: ClienteUpdate) -> dict:
    return dto_to_model_data(dto, exclude_unset=True)
