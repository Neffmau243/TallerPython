from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config.cors import configure_cors
from app.config.settings import get_settings
from app.config.swagger import get_fastapi_kwargs
from app.core.database import engine
from app.routers.api import api_router


settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(**get_fastapi_kwargs(settings), lifespan=lifespan)
configure_cors(app, settings)

app.include_router(api_router, prefix=settings.API_PREFIX)
