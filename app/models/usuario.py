from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, String
from sqlalchemy.dialects.mysql import BIGINT as MYSQL_BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.enums import EstadoUsuario, RolUsuario
from app.models.mixins import MYSQL_TABLE_ARGS

if TYPE_CHECKING:
    from app.models.servicio import Servicio


class Usuario(Base):
    __tablename__ = "usuarios"
    __table_args__ = (
        CheckConstraint(
            "rol IN ('admin', 'recepcionista', 'mecanico')",
            name="ck_usuarios_rol_valido",
        ),
        CheckConstraint(
            "estado IN ('activo', 'inactivo')",
            name="ck_usuarios_estado_valido",
        ),
        MYSQL_TABLE_ARGS,
    )

    id_usuario: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )
    nombre: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    contrasena_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    rol: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default=RolUsuario.RECEPCIONISTA.value,
        server_default=RolUsuario.RECEPCIONISTA.value,
    )
    estado: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default=EstadoUsuario.ACTIVO.value,
        server_default=EstadoUsuario.ACTIVO.value,
    )

    servicios_registrados: Mapped[list[Servicio]] = relationship(
        back_populates="usuario",
        lazy="selectin",
    )
