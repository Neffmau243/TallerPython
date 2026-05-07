from app.schemas.auth import LoginRequest, TokenResponse
from app.schemas.cliente import ClienteCreate, ClienteEstadoUpdate, ClienteRead, ClienteUpdate
from app.schemas.dashboard import DashboardSummary
from app.schemas.historial import HistorialServicioRead
from app.schemas.metodo_pago import MetodoPagoCreate, MetodoPagoRead, MetodoPagoUpdate
from app.schemas.pago import PagoCreate, PagoRead, PagoUpdate
from app.schemas.servicio import (
    OrdenMantenimientoCreate,
    ServicioCreate,
    ServicioEstadoUpdate,
    ServicioRead,
    ServicioUpdate,
)
from app.schemas.usuario import UsuarioCreate, UsuarioInDB, UsuarioRead, UsuarioUpdate
from app.schemas.vehiculo import VehiculoCreate, VehiculoRead, VehiculoUpdate

__all__ = [
    "DashboardSummary",
    "ClienteCreate",
    "ClienteEstadoUpdate",
    "ClienteRead",
    "ClienteUpdate",
    "HistorialServicioRead",
    "LoginRequest",
    "MetodoPagoCreate",
    "MetodoPagoRead",
    "MetodoPagoUpdate",
    "OrdenMantenimientoCreate",
    "PagoCreate",
    "PagoRead",
    "PagoUpdate",
    "ServicioCreate",
    "ServicioEstadoUpdate",
    "ServicioRead",
    "ServicioUpdate",
    "UsuarioCreate",
    "UsuarioInDB",
    "UsuarioRead",
    "UsuarioUpdate",
    "VehiculoCreate",
    "VehiculoRead",
    "VehiculoUpdate",
    "TokenResponse",
]
