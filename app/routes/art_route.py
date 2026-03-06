import structlog
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.art_schema import ArtCreate, ArtUpdate, ArtResponse
from app.services.art_service import ArtService
from app.db.dependencies import get_db

logger = structlog.get_logger()

router = APIRouter(prefix="/arts", tags=["Arts"])


@router.get("/", response_model=list[ArtResponse])
async def get_arts(db: AsyncSession = Depends(get_db)):
    logger.info("API request: get all arts")
    return await ArtService.get_all_arts(db)


@router.get("/{art_id}", response_model=ArtResponse)
async def get_art(art_id: int, db: AsyncSession = Depends(get_db)):
    logger.info("API request: get art", art_id=art_id)
    return await ArtService.get_art_by_id(db, art_id)


@router.post("/", response_model=ArtResponse)
async def create_art(data: ArtCreate, db: AsyncSession = Depends(get_db)):
    logger.info("API request: create art")
    return await ArtService.create_art(db, data)


@router.put("/{art_id}", response_model=ArtResponse)
async def update_art(
    art_id: int,
    data: ArtUpdate,
    db: AsyncSession = Depends(get_db),
):
    logger.info("API request: update art", art_id=art_id)
    return await ArtService.update_art(db, art_id, data)


@router.delete("/{art_id}")
async def delete_art(art_id: int, db: AsyncSession = Depends(get_db)):
    logger.info("API request: delete art", art_id=art_id)
    return await ArtService.delete_art(db, art_id)