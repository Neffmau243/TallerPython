from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, String, func
from sqlalchemy.dialects.mysql import BIGINT as MYSQL_BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.enums import EstadoCliente
from app.models.mixins import MYSQL_TABLE_ARGS

if TYPE_CHECKING:
    from app.models.vehiculo import Vehiculo


class Cliente(Base):
    __tablename__ = "clientes"
    __table_args__ = (
        CheckConstraint(
            "estado IN ('activo', 'inactivo')",
            name="ck_clientes_estado_valido",
        ),
        MYSQL_TABLE_ARGS,
    )

    id_cliente: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )
    nombre_completo: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    telefono: Mapped[str | None] = mapped_column(String(30), nullable=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True, unique=True)
    estado: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=EstadoCliente.ACTIVO.value,
        server_default=EstadoCliente.ACTIVO.value,
        index=True,
    )
    fecha_registro: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    vehiculos: Mapped[list[Vehiculo]] = relationship(
        back_populates="cliente",
        lazy="selectin",
    )
