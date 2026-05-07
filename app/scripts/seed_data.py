import asyncio
from datetime import datetime, timedelta
from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.core.database_admin import init_database
from app.mappers import (
    cliente_create_to_model_data,
    metodo_pago_create_to_model_data,
    pago_create_to_model_data,
    servicio_create_to_model_data,
    vehiculo_create_to_model_data,
)
from app.models.cliente import Cliente
from app.models.enums import EstadoServicio, RolUsuario
from app.models.metodo_pago import MetodoPago
from app.models.pago import Pago
from app.models.servicio import Servicio
from app.models.usuario import Usuario
from app.models.vehiculo import Vehiculo
from app.repositories import (
    cliente_repository,
    metodo_pago_repository,
    pago_repository,
    servicio_repository,
    usuario_repository,
    vehiculo_repository,
)
from app.schemas import (
    ClienteCreate,
    MetodoPagoCreate,
    PagoCreate,
    ServicioCreate,
    UsuarioCreate,
    VehiculoCreate,
)
from app.services import usuario_service


async def _get_or_create_metodo_pago(
    db: AsyncSession,
    stats: dict[str, int],
    nombre: str,
) -> MetodoPago:
    existing = await metodo_pago_repository.get_by_nombre(db, nombre)
    if existing:
        return existing

    stats["metodos_pago"] += 1
    return await metodo_pago_repository.create(
        db,
        metodo_pago_create_to_model_data(MetodoPagoCreate(nombre=nombre)),
    )


async def _get_or_create_usuario(
    db: AsyncSession,
    stats: dict[str, int],
    dto: UsuarioCreate,
) -> Usuario:
    existing = await usuario_repository.get_by_email(db, dto.email)
    if existing:
        return existing

    stats["usuarios"] += 1
    return await usuario_service.create_usuario(db, dto)


async def _get_or_create_cliente(
    db: AsyncSession,
    stats: dict[str, int],
    dto: ClienteCreate,
) -> Cliente:
    existing = await cliente_repository.get_by_email(db, str(dto.email))
    if existing:
        return existing

    stats["clientes"] += 1
    return await cliente_repository.create(db, cliente_create_to_model_data(dto))


async def _get_or_create_vehiculo(
    db: AsyncSession,
    stats: dict[str, int],
    dto: VehiculoCreate,
) -> Vehiculo:
    existing = await vehiculo_repository.get_by_placa(db, dto.placa)
    if existing:
        return existing

    stats["vehiculos"] += 1
    return await vehiculo_repository.create(db, vehiculo_create_to_model_data(dto))


async def _get_or_create_servicio(
    db: AsyncSession,
    stats: dict[str, int],
    dto: ServicioCreate,
    *,
    fecha_ingreso: datetime,
) -> Servicio:
    existing = await servicio_repository.get_by_vehicle_and_description(
        db,
        id_vehiculo=dto.id_vehiculo,
        descripcion_trabajo=dto.descripcion_trabajo,
    )
    if existing:
        return existing

    data = servicio_create_to_model_data(dto)
    data["fecha_ingreso"] = fecha_ingreso

    stats["servicios"] += 1
    return await servicio_repository.create(db, data)


async def _get_or_create_pago(
    db: AsyncSession,
    stats: dict[str, int],
    dto: PagoCreate,
    *,
    fecha_pago: datetime,
) -> Pago:
    existing = await pago_repository.get_by_service_method_amount(
        db,
        id_servicio=dto.id_servicio,
        id_metodo_pago=dto.id_metodo_pago,
        monto=dto.monto,
    )
    if existing:
        return existing

    data = pago_create_to_model_data(dto)
    data["fecha_pago"] = fecha_pago

    stats["pagos"] += 1
    return await pago_repository.create(db, data)


async def seed_database() -> dict[str, int]:
    await init_database()
    now = datetime.now()
    stats = {
        "metodos_pago": 0,
        "usuarios": 0,
        "clientes": 0,
        "vehiculos": 0,
        "servicios": 0,
        "pagos": 0,
    }

    async with AsyncSessionLocal() as db:
        try:
            efectivo = await _get_or_create_metodo_pago(db, stats, "efectivo")
            tarjeta = await _get_or_create_metodo_pago(db, stats, "tarjeta")
            transferencia = await _get_or_create_metodo_pago(db, stats, "transferencia")

            admin = await _get_or_create_usuario(
                db,
                stats,
                UsuarioCreate(
                    nombre="Admin Taller",
                    email="admin@taller.com",
                    contrasena="Admin12345",
                    rol=RolUsuario.ADMIN,
                ),
            )
            recepcionista = await _get_or_create_usuario(
                db,
                stats,
                UsuarioCreate(
                    nombre="Mariana Recepcion",
                    email="recepcion@taller.com",
                    contrasena="Recepcion12345",
                    rol=RolUsuario.RECEPCIONISTA,
                ),
            )
            mecanico = await _get_or_create_usuario(
                db,
                stats,
                UsuarioCreate(
                    nombre="Luis Mecanico",
                    email="mecanico@taller.com",
                    contrasena="Mecanico12345",
                    rol=RolUsuario.MECANICO,
                ),
            )

            ana = await _get_or_create_cliente(
                db,
                stats,
                ClienteCreate(
                    nombre_completo="Ana Torres",
                    telefono="987654321",
                    email="ana.torres@example.com",
                ),
            )
            carlos = await _get_or_create_cliente(
                db,
                stats,
                ClienteCreate(
                    nombre_completo="Carlos Medina",
                    telefono="976543210",
                    email="carlos.medina@example.com",
                ),
            )
            lucia = await _get_or_create_cliente(
                db,
                stats,
                ClienteCreate(
                    nombre_completo="Lucia Rojas",
                    telefono="965432109",
                    email="lucia.rojas@example.com",
                ),
            )

            corolla = await _get_or_create_vehiculo(
                db,
                stats,
                VehiculoCreate(
                    placa="ABC-123",
                    marca="Toyota",
                    modelo="Corolla",
                    anio=2018,
                    color="Plata",
                    id_cliente=ana.id_cliente,
                ),
            )
            crv = await _get_or_create_vehiculo(
                db,
                stats,
                VehiculoCreate(
                    placa="BKT-482",
                    marca="Honda",
                    modelo="CR-V",
                    anio=2020,
                    color="Azul",
                    id_cliente=ana.id_cliente,
                ),
            )
            sentra = await _get_or_create_vehiculo(
                db,
                stats,
                VehiculoCreate(
                    placa="MEC-905",
                    marca="Nissan",
                    modelo="Sentra",
                    anio=2016,
                    color="Blanco",
                    id_cliente=carlos.id_cliente,
                ),
            )
            tucson = await _get_or_create_vehiculo(
                db,
                stats,
                VehiculoCreate(
                    placa="TRK-221",
                    marca="Hyundai",
                    modelo="Tucson",
                    anio=2022,
                    color="Negro",
                    id_cliente=lucia.id_cliente,
                ),
            )

            cambio_aceite = await _get_or_create_servicio(
                db,
                stats,
                ServicioCreate(
                    id_vehiculo=corolla.id_vehiculo,
                    descripcion_trabajo="Cambio de aceite y filtro",
                    fecha_estimada_entrega=now - timedelta(days=6),
                    estado=EstadoServicio.COMPLETADO,
                    id_usuario=recepcionista.id_usuario,
                ),
                fecha_ingreso=now - timedelta(days=7),
            )
            frenos = await _get_or_create_servicio(
                db,
                stats,
                ServicioCreate(
                    id_vehiculo=crv.id_vehiculo,
                    descripcion_trabajo="Revision y ajuste de frenos",
                    fecha_estimada_entrega=now + timedelta(days=1),
                    estado=EstadoServicio.EN_PROCESO,
                    id_usuario=mecanico.id_usuario,
                ),
                fecha_ingreso=now - timedelta(days=2),
            )
            preventivo = await _get_or_create_servicio(
                db,
                stats,
                ServicioCreate(
                    id_vehiculo=sentra.id_vehiculo,
                    descripcion_trabajo="Mantenimiento preventivo 10000 km",
                    fecha_estimada_entrega=now - timedelta(days=12),
                    estado=EstadoServicio.COMPLETADO,
                    id_usuario=mecanico.id_usuario,
                ),
                fecha_ingreso=now - timedelta(days=14),
            )
            electrico = await _get_or_create_servicio(
                db,
                stats,
                ServicioCreate(
                    id_vehiculo=tucson.id_vehiculo,
                    descripcion_trabajo="Diagnostico electrico general",
                    fecha_estimada_entrega=now + timedelta(days=3),
                    estado=EstadoServicio.PENDIENTE,
                    id_usuario=admin.id_usuario,
                ),
                fecha_ingreso=now,
            )
            alineacion = await _get_or_create_servicio(
                db,
                stats,
                ServicioCreate(
                    id_vehiculo=corolla.id_vehiculo,
                    descripcion_trabajo="Alineacion y balanceo",
                    fecha_estimada_entrega=now - timedelta(days=29),
                    estado=EstadoServicio.COMPLETADO,
                    id_usuario=mecanico.id_usuario,
                ),
                fecha_ingreso=now - timedelta(days=30),
            )

            await _get_or_create_pago(
                db,
                stats,
                PagoCreate(
                    id_servicio=cambio_aceite.id_servicio,
                    monto=Decimal("180.00"),
                    id_metodo_pago=efectivo.id_metodo,
                    notas="Pago total del servicio.",
                ),
                fecha_pago=now - timedelta(days=6),
            )
            await _get_or_create_pago(
                db,
                stats,
                PagoCreate(
                    id_servicio=preventivo.id_servicio,
                    monto=Decimal("420.00"),
                    id_metodo_pago=tarjeta.id_metodo,
                    notas="Primer pago del mantenimiento preventivo.",
                ),
                fecha_pago=now - timedelta(days=13),
            )
            await _get_or_create_pago(
                db,
                stats,
                PagoCreate(
                    id_servicio=preventivo.id_servicio,
                    monto=Decimal("250.00"),
                    id_metodo_pago=transferencia.id_metodo,
                    notas="Saldo cancelado por transferencia.",
                ),
                fecha_pago=now - timedelta(days=12),
            )
            await _get_or_create_pago(
                db,
                stats,
                PagoCreate(
                    id_servicio=alineacion.id_servicio,
                    monto=Decimal("120.00"),
                    id_metodo_pago=efectivo.id_metodo,
                    notas="Pago total de alineacion y balanceo.",
                ),
                fecha_pago=now - timedelta(days=29),
            )
            await _get_or_create_pago(
                db,
                stats,
                PagoCreate(
                    id_servicio=frenos.id_servicio,
                    monto=Decimal("100.00"),
                    id_metodo_pago=transferencia.id_metodo,
                    notas="Adelanto para repuestos.",
                ),
                fecha_pago=now - timedelta(days=1),
            )

            # Keep the pending service visible in operations without payment yet.
            _ = electrico

            await db.commit()
        except Exception:
            await db.rollback()
            raise

    return stats


async def main() -> None:
    try:
        stats = await seed_database()
    except Exception as exc:
        print(f"Seed failed: {exc}")
        raise SystemExit(1) from exc

    print("Seed completed:")
    for table_name, inserted_count in stats.items():
        print(f"- {table_name}: {inserted_count} inserted")


if __name__ == "__main__":
    asyncio.run(main())
