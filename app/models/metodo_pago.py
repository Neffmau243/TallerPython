from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.dialects.mysql import BIGINT as MYSQL_BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.mixins import MYSQL_TABLE_ARGS

if TYPE_CHECKING:
    from app.models.pago import Pago


class MetodoPago(Base):
    __tablename__ = "metodos_pago"
    __table_args__ = MYSQL_TABLE_ARGS

    id_metodo: Mapped[int] = mapped_column(
        MYSQL_BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )
    nombre: Mapped[str] = mapped_column(String(60), nullable=False, unique=True)

    pagos: Mapped[list[Pago]] = relationship(
        back_populates="metodo_pago",
        lazy="selectin",
    )
