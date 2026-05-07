from app.repositories.cliente_repository import ClienteRepository, cliente_repository
from app.repositories.metodo_pago_repository import MetodoPagoRepository, metodo_pago_repository
from app.repositories.pago_repository import PagoRepository, pago_repository
from app.repositories.servicio_repository import ServicioRepository, servicio_repository
from app.repositories.usuario_repository import UsuarioRepository, usuario_repository
from app.repositories.vehiculo_repository import VehiculoRepository, vehiculo_repository

__all__ = [
    "ClienteRepository",
    "MetodoPagoRepository",
    "PagoRepository",
    "ServicioRepository",
    "UsuarioRepository",
    "VehiculoRepository",
    "cliente_repository",
    "metodo_pago_repository",
    "pago_repository",
    "servicio_repository",
    "usuario_repository",
    "vehiculo_repository",
]
