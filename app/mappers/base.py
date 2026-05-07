from enum import Enum
from typing import Any

from pydantic import BaseModel, SecretStr


def dto_to_model_data(
    dto: BaseModel,
    *,
    exclude_unset: bool = False,
    exclude_none: bool = False,
) -> dict[str, Any]:
    data = dto.model_dump(
        exclude_unset=exclude_unset,
        exclude_none=exclude_none,
        mode="python",
    )
    return {key: _normalize_value(value) for key, value in data.items()}


def _normalize_value(value: Any) -> Any:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, SecretStr):
        return value.get_secret_value()
    return value
