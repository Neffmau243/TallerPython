from typing import cast

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.cliente import Cliente
from app.repositories.cliente_repository import cliente_repository


@pytest.mark.asyncio
async def test_create_rejects_unknown_fields_before_using_db() -> None:
    with pytest.raises(ValueError, match="campo_inexistente"):
        await cliente_repository.create(
            cast(AsyncSession, object()),
            {
                "nombre_completo": "Ana Torres",
                "campo_inexistente": "valor",
            },
        )


@pytest.mark.asyncio
async def test_update_rejects_unknown_fields_before_mutating_entity() -> None:
    cliente = Cliente(nombre_completo="Ana Torres")

    with pytest.raises(ValueError, match="campo_inexistente"):
        await cliente_repository.update(
            cast(AsyncSession, object()),
            cliente,
            {"campo_inexistente": "valor"},
        )

    assert not hasattr(cliente, "campo_inexistente")
