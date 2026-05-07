from app.services.auth_service import AuthService, auth_service
from app.services.cliente_service import ClienteService, cliente_service
from app.services.dashboard_service import DashboardService, dashboard_service
from app.services.historial_service import HistorialService, historial_service
from app.services.pago_service import PagoService, pago_service
from app.services.servicio_service import ServicioService, servicio_service
from app.services.usuario_service import UsuarioService, usuario_service
from app.services.vehiculo_service import VehiculoService, vehiculo_service

__all__ = [
    "AuthService",
    "ClienteService",
    "DashboardService",
    "HistorialService",
    "PagoService",
    "ServicioService",
    "UsuarioService",
    "VehiculoService",
    "auth_service",
    "cliente_service",
    "dashboard_service",
    "historial_service",
    "pago_service",
    "servicio_service",
    "usuario_service",
    "vehiculo_service",
]
