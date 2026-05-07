from app.config.settings import Settings


OPENAPI_TAGS = [
    {"name": "auth", "description": "Login, sesion y usuario autenticado."},
    {"name": "dashboard", "description": "Resumen rapido del taller."},
    {"name": "clientes", "description": "Gestion de clientes."},
    {"name": "vehiculos", "description": "Gestion de vehiculos por cliente."},
    {"name": "servicios", "description": "Ordenes de mantenimiento."},
    {"name": "pagos", "description": "Pagos asociados a servicios."},
    {"name": "historial", "description": "Servicios completados como proyeccion."},
    {"name": "health", "description": "Estado de la API."},
]


def get_fastapi_kwargs(settings: Settings) -> dict:
    return {
        "title": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug": settings.DEBUG,
        "docs_url": settings.SWAGGER_DOCS_URL,
        "redoc_url": settings.SWAGGER_REDOC_URL,
        "openapi_url": settings.OPENAPI_URL,
        "openapi_tags": OPENAPI_TAGS,
        "swagger_ui_parameters": {
            "persistAuthorization": True,
            "displayRequestDuration": True,
        },
    }
