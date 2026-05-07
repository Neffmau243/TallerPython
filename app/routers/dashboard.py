from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.auth import get_current_active_user
from app.core.database import get_db
from app.models.usuario import Usuario
from app.schemas.dashboard import DashboardSummary
from app.services import dashboard_service


router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/", response_model=DashboardSummary)
async def get_dashboard(
    db: AsyncSession = Depends(get_db),
    _: Usuario = Depends(get_current_active_user),
) -> DashboardSummary:
    return await dashboard_service.get_summary(db)
