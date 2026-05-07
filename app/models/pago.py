from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Numeric, Text, func
from sqlalchemy.dialects.mysql import BIGINT as MYSQL_BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.mixins import MYSQL_TABLE_ARGS

if TYPE_CHECKING:
    from app.models.metodo_pago import MetodoPago
    from app.models.servicio import Servicio


class Pago(Base):
    __tablename__ = "pagos"
    __table_args__ = (
        CheckConstraint("monto > 0", name="ck_pagos_monto_positivo"),
        Index("ix_pagos_id_servicio", "id_servicio"),
        Index("ix_pagos_fecha_pago", "fecha_pago"),
        MYSQL_TABLE_ARGS,
    )

    id_pago: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )
    id_servicio: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        ForeignKey("servicios.id_servicio", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    monto: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    id_metodo_pago: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        ForeignKey("metodos_pago.id_metodo", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    fecha_pago: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )
    notas: Mapped[str | None] = mapped_column(Text, nullable=True)

    servicio: Mapped[Servicio] = relationship(
        back_populates="pagos",
        lazy="selectin",
    )
    metodo_pago: Mapped[MetodoPago] = relationship(
        back_populates="pagos",
        lazy="selectin",
    )
