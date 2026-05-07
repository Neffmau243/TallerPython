from app.mappers.base import dto_to_model_data
from app.schemas.servicio import ServicioCreate, ServicioEstadoUpdate, ServicioUpdate


def servicio_create_to_model_data(dto: ServicioCreate) -> dict:
    return dto_to_model_data(dto, exclude_none=True)


def servicio_update_to_model_data(dto: ServicioUpdate) -> dict:
    return dto_to_model_data(dto, exclude_unset=True)


def servicio_estado_update_to_model_data(dto: ServicioEstadoUpdate) -> dict:
    return dto_to_model_data(dto)
