from app.mappers.base import dto_to_model_data
from app.schemas.vehiculo import VehiculoCreate, VehiculoUpdate


def vehiculo_create_to_model_data(dto: VehiculoCreate) -> dict:
    return dto_to_model_data(dto, exclude_none=True)


def vehiculo_update_to_model_data(dto: VehiculoUpdate) -> dict:
    return dto_to_model_data(dto, exclude_unset=True)
