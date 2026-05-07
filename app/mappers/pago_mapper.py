from app.mappers.base import dto_to_model_data
from app.schemas.pago import PagoCreate, PagoUpdate


def pago_create_to_model_data(dto: PagoCreate) -> dict:
    return dto_to_model_data(dto, exclude_none=True)


def pago_update_to_model_data(dto: PagoUpdate) -> dict:
    return dto_to_model_data(dto, exclude_unset=True)
