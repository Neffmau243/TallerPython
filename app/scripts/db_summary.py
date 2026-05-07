import asyncio
import json

from app.core.database import AsyncSessionLocal
from app.repositories import (
    cliente_repository,
    metodo_pago_repository,
    pago_repository,
    servicio_repository,
    usuario_repository,
    vehiculo_repository,
)


async def get_database_summary() -> dict[str, int]:
    async with AsyncSessionLocal() as db:
        historial = await servicio_repository.list_historial(db)
        return {
            "clientes": await cliente_repository.count(db),
            "vehiculos": await vehiculo_repository.count(db),
            "usuarios": await usuario_repository.count(db),
            "servicios": await servicio_repository.count(db),
            "metodos_pago": await metodo_pago_repository.count(db),
            "pagos": await pago_repository.count(db),
            "historial_completados": len(historial),
        }


async def main() -> None:
    summary = await get_database_summary()
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
