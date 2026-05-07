from enum import StrEnum


class EstadoServicio(StrEnum):
    PENDIENTE = "pendiente"
    EN_PROCESO = "en proceso"
    COMPLETADO = "completado"


class RolUsuario(StrEnum):
    ADMIN = "admin"
    RECEPCIONISTA = "recepcionista"
    MECANICO = "mecanico"


class EstadoUsuario(StrEnum):
    ACTIVO = "activo"
    INACTIVO = "inactivo"


class EstadoCliente(StrEnum):
    ACTIVO = "activo"
    INACTIVO = "inactivo"
