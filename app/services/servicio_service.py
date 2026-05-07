from sqlalchemy.ext.asyncio import AsyncSession

from app.mappers import servicio_estado_update_to_model_data
from app.models.enums import EstadoServicio
from app.models.servicio import Servicio
from app.models.usuario import Usuario
from app.repositories import servicio_repository, vehiculo_repository
from app.schemas.servicio import OrdenMantenimientoCreate, ServicioEstadoUpdate
from app.services.exceptions import BusinessRuleError, NotFoundError


ALLOWED_TRANSITIONS = {
    EstadoServicio.PENDIENTE.value: {EstadoServicio.EN_PROCESO.value, EstadoServicio.COMPLETADO.value},
    EstadoServicio.EN_PROCESO.value: {EstadoServicio.COMPLETADO.value},
    EstadoServicio.COMPLETADO.value: set(),
}


class ServicioService:
    async def crear_orden_mantenimiento(
        self,
        db: AsyncSession,
        dto: OrdenMantenimientoCreate,
        usuario: Usuario,
    ) -> Servicio:
        vehiculo = await vehiculo_repository.get_by_id(db, dto.id_vehiculo)
        if vehiculo is None:
            raise NotFoundError("Vehiculo no encontrado")

        data = {
            "id_vehiculo": dto.id_vehiculo,
            "descripcion_trabajo": dto.descripcion_trabajo,
            "fecha_estimada_entrega": dto.fecha_estimada_entrega,
            "estado": EstadoServicio.PENDIENTE.value,
            "id_usuario": usuario.id_usuario,
        }
        return await servicio_repository.create(db, data)

    async def actualizar_estado(
        self,
        db: AsyncSession,
        id_servicio: int,
        dto: ServicioEstadoUpdate,
    ) -> Servicio:
        servicio = await servicio_repository.get_by_id(db, id_servicio)
        if servicio is None:
            raise NotFoundError("Servicio no encontrado")

        data = servicio_estado_update_to_model_data(dto)
        nuevo_estado = data["estado"]
        estado_actual = servicio.estado

        if nuevo_estado == estado_actual:
            return servicio

        if nuevo_estado not in ALLOWED_TRANSITIONS.get(estado_actual, set()):
            raise BusinessRuleError(
                f"No se puede cambiar el servicio de '{estado_actual}' a '{nuevo_estado}'"
            )

        return await servicio_repository.update(db, servicio, data)

    async def list_servicios_recientes(
        self,
        db: AsyncSession,
        *,
        offset: int = 0,
        limit: int = 10,
    ) -> list[Servicio]:
        return await servicio_repository.list_recent(db, offset=offset, limit=limit)

    async def list_ordenes_activas(
        self,
        db: AsyncSession,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> list[Servicio]:
        return await servicio_repository.list_active(db, offset=offset, limit=limit)

    async def get_servicio(self, db: AsyncSession, id_servicio: int) -> Servicio:
        servicio = await servicio_repository.get_by_id(db, id_servicio)
        if servicio is None:
            raise NotFoundError("Servicio no encontrado")
        return servicio


servicio_service = ServicioService()
