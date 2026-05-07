from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, Index, SmallInteger, String
from sqlalchemy.dialects.mysql import BIGINT as MYSQL_BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.mixins import MYSQL_TABLE_ARGS

if TYPE_CHECKING:
    from app.models.cliente import Cliente
    from app.models.servicio import Servicio


class Vehiculo(Base):
    __tablename__ = "vehiculos"
    __table_args__ = (
        CheckConstraint("anio >= 1900 AND anio <= 2100", name="ck_vehiculos_anio_rango"),
        Index("ix_vehiculos_id_cliente", "id_cliente"),
        MYSQL_TABLE_ARGS,
    )

    id_vehiculo: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )
    placa: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    marca: Mapped[str] = mapped_column(String(80), nullable=False)
    modelo: Mapped[str] = mapped_column(String(80), nullable=False)
    anio: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    color: Mapped[str | None] = mapped_column(String(50), nullable=True)
    id_cliente: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        ForeignKey("clientes.id_cliente", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )

    cliente: Mapped[Cliente] = relationship(
        back_populates="vehiculos",
        lazy="selectin",
    )
    servicios: Mapped[list[Servicio]] = relationship(
        back_populates="vehiculo",
        lazy="selectin",
    )
