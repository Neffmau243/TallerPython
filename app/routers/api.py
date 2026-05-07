from fastapi import APIRouter

from app.routers import auth, clientes, dashboard, health, historial, pagos, servicios, vehiculos

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(dashboard.router)
api_router.include_router(clientes.router)
api_router.include_router(vehiculos.router)
api_router.include_router(servicios.router)
api_router.include_router(pagos.router)
api_router.include_router(historial.router)
