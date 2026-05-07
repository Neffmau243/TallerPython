from sqlalchemy.ext.asyncio import AsyncSession

from app.mappers import cliente_create_to_model_data, cliente_update_to_model_data
from app.models.cliente import Cliente
from app.models.enums import EstadoCliente
from app.repositories import cliente_repository
from app.schemas.cliente import ClienteCreate, ClienteUpdate
from app.services.exceptions import ConflictError, NotFoundError


class ClienteService:
    async def create_cliente(self, db: AsyncSession, dto: ClienteCreate) -> Cliente:
        if dto.email:
            existing = await cliente_repository.get_by_email(db, str(dto.email))
            if existing:
                raise ConflictError("Ya existe un cliente con ese email")

        return await cliente_repository.create(db, cliente_create_to_model_data(dto))

    async def list_clientes(
        self,
        db: AsyncSession,
        *,
        estado: EstadoCliente | None = None,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Cliente]:
        return await cliente_repository.list_with_filters(
            db,
            estado=estado,
            offset=offset,
            limit=limit,
        )

    async def get_cliente(self, db: AsyncSession, id_cliente: int) -> Cliente:
        cliente = await cliente_repository.get_by_id(db, id_cliente)
        if cliente is None:
            raise NotFoundError("Cliente no encontrado")
        return cliente

    async def update_cliente(
        self,
        db: AsyncSession,
        id_cliente: int,
        dto: ClienteUpdate,
    ) -> Cliente:
        cliente = await self.get_cliente(db, id_cliente)
        data = cliente_update_to_model_data(dto)

        if email := data.get("email"):
            existing = await cliente_repository.get_by_email(db, email)
            if existing and existing.id_cliente != id_cliente:
                raise ConflictError("Ya existe un cliente con ese email")

        return await cliente_repository.update(db, cliente, data)

    async def desactivar_cliente(self, db: AsyncSession, id_cliente: int) -> Cliente:
        cliente = await self.get_cliente(db, id_cliente)
        return await cliente_repository.update(
            db,
            cliente,
            {"estado": EstadoCliente.INACTIVO.value},
        )

    async def activar_cliente(self, db: AsyncSession, id_cliente: int) -> Cliente:
        cliente = await self.get_cliente(db, id_cliente)
        return await cliente_repository.update(
            db,
            cliente,
            {"estado": EstadoCliente.ACTIVO.value},
        )


cliente_service = ClienteService()
