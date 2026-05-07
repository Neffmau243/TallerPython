from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, String, Text, func
from sqlalchemy.dialects.mysql import BIGINT as MYSQL_BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.enums import EstadoServicio
from app.models.mixins import MYSQL_TABLE_ARGS

if TYPE_CHECKING:
    from app.models.pago import Pago
    from app.models.usuario import Usuario
    from app.models.vehiculo import Vehiculo


class Servicio(Base):
    __tablename__ = "servicios"
    __table_args__ = (
        CheckConstraint(
            "estado IN ('pendiente', 'en proceso', 'completado')",
            name="ck_servicios_estado_valido",
        ),
        Index("ix_servicios_estado", "estado"),
        Index("ix_servicios_fecha_ingreso", "fecha_ingreso"),
        Index("ix_servicios_vehiculo_estado", "id_vehiculo", "estado"),
        MYSQL_TABLE_ARGS,
    )

    id_servicio: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )
    id_vehiculo: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        ForeignKey("vehiculos.id_vehiculo", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    descripcion_trabajo: Mapped[str] = mapped_column(Text, nullable=False)
    fecha_ingreso: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )
    fecha_estimada_entrega: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    estado: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=EstadoServicio.PENDIENTE.value,
        server_default=EstadoServicio.PENDIENTE.value,
    )
    id_usuario: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        ForeignKey("usuarios.id_usuario", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )

    vehiculo: Mapped[Vehiculo] = relationship(
        back_populates="servicios",
        lazy="selectin",
    )
    usuario: Mapped[Usuario] = relationship(
        back_populates="servicios_registrados",
        lazy="selectin",
    )
    pagos: Mapped[list[Pago]] = relationship(
        back_populates="servicio",
        lazy="selectin",
    )
