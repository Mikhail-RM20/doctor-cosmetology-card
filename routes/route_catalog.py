from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import CategoryOut
from services import get_catalog

router = APIRouter()


@router.get("/catalog", response_model=list[CategoryOut], status_code=status.HTTP_200_OK)
async def catalog(
    db: AsyncSession = Depends(get_db),
):
    return await get_catalog(db=db)