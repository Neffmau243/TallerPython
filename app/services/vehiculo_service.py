from sqlalchemy.ext.asyncio import AsyncSession

from app.mappers import vehiculo_create_to_model_data, vehiculo_update_to_model_data
from app.models.vehiculo import Vehiculo
from app.repositories import cliente_repository, vehiculo_repository
from app.schemas.vehiculo import VehiculoCreate, VehiculoUpdate
from app.services.exceptions import ConflictError, NotFoundError


class VehiculoService:
    async def create_vehiculo(self, db: AsyncSession, dto: VehiculoCreate) -> Vehiculo:
        cliente = await cliente_repository.get_by_id(db, dto.id_cliente)
        if cliente is None:
            raise NotFoundError("Cliente no encontrado")

        existing = await vehiculo_repository.get_by_placa(db, dto.placa)
        if existing:
            raise ConflictError("Ya existe un vehiculo con esa placa")

        return await vehiculo_repository.create(db, vehiculo_create_to_model_data(dto))

    async def list_vehiculos(
        self,
        db: AsyncSession,
        id_cliente: int | None = None,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Vehiculo]:
        if id_cliente is not None:
            return await vehiculo_repository.list_by_cliente(
                db,
                id_cliente,
                offset=offset,
                limit=limit,
            )
        return await vehiculo_repository.list(db, offset=offset, limit=limit)

    async def get_vehiculo(self, db: AsyncSession, id_vehiculo: int) -> Vehiculo:
        vehiculo = await vehiculo_repository.get_by_id(db, id_vehiculo)
        if vehiculo is None:
            raise NotFoundError("Vehiculo no encontrado")
        return vehiculo

    async def update_vehiculo(
        self,
        db: AsyncSession,
        id_vehiculo: int,
        dto: VehiculoUpdate,
    ) -> Vehiculo:
        vehiculo = await self.get_vehiculo(db, id_vehiculo)
        data = vehiculo_update_to_model_data(dto)

        if id_cliente := data.get("id_cliente"):
            cliente = await cliente_repository.get_by_id(db, id_cliente)
            if cliente is None:
                raise NotFoundError("Cliente no encontrado")

        if placa := data.get("placa"):
            existing = await vehiculo_repository.get_by_placa(db, placa)
            if existing and existing.id_vehiculo != id_vehiculo:
                raise ConflictError("Ya existe un vehiculo con esa placa")

        return await vehiculo_repository.update(db, vehiculo, data)


vehiculo_service = VehiculoService()
