from app.mappers.base import dto_to_model_data
from app.schemas.metodo_pago import MetodoPagoCreate, MetodoPagoUpdate


def metodo_pago_create_to_model_data(dto: MetodoPagoCreate) -> dict:
    return dto_to_model_data(dto)


def metodo_pago_update_to_model_data(dto: MetodoPagoUpdate) -> dict:
    return dto_to_model_data(dto, exclude_unset=True)
