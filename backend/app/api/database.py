from fastapi import APIRouter
from sqlalchemy import text

from app.core.dependencies import get_db

from fastapi import Depends

from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(
    prefix="/database",
    tags=["Database"],
)


@router.get("/health")
async def database_health(
    db: AsyncSession = Depends(get_db),
):

    await db.execute(text("SELECT 1"))

    return {
        "database": "Connected"
    }