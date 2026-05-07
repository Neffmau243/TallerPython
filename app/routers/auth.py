from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.auth import get_current_active_user
from app.core.database import get_db
from app.models.usuario import Usuario
from app.routers.errors import service_error_to_http_exception
from app.schemas.auth import LoginRequest, TokenResponse
from app.schemas.usuario import UsuarioRead
from app.services import auth_service
from app.services.exceptions import ServiceError


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
) -> TokenResponse:
    try:
        return await auth_service.login(
            db,
            email=form_data.username,
            password=form_data.password,
        )
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.post("/login-json", response_model=TokenResponse)
async def login_json(
    credentials: LoginRequest,
    db: AsyncSession = Depends(get_db),
) -> TokenResponse:
    try:
        return await auth_service.login(
            db,
            email=str(credentials.email),
            password=credentials.contrasena,
        )
    except ServiceError as exc:
        raise service_error_to_http_exception(exc)


@router.get("/me", response_model=UsuarioRead)
async def get_me(current_user: Usuario = Depends(get_current_active_user)) -> Usuario:
    return current_user
