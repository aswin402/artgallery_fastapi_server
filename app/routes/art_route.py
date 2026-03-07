import structlog
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.art_schema import ArtCreate, ArtUpdate, ArtResponse, ArtCreateForm
from app.services.art_service import ArtService
from app.db.dependencies import get_db
from app.services.image_service import save_image
from app.models.art import Art

logger = structlog.get_logger()

router = APIRouter(prefix="/art", tags=["Arts"])


@router.get("/", response_model=list[ArtResponse])
async def get_arts(db: AsyncSession = Depends(get_db)):
    logger.info("API request: get all arts")
    return await ArtService.get_all_arts(db)


@router.get("/{art_id}", response_model=ArtResponse)
async def get_art(art_id: int, db: AsyncSession = Depends(get_db)):
    logger.info("API request: get art", art_id=art_id)
    return await ArtService.get_art_by_id(db, art_id)


@router.post("/", response_model=ArtResponse)
async def create_art(
    form_data: ArtCreateForm = Depends(),
    image: UploadFile | None = File(None),
    db: AsyncSession = Depends(get_db)
):
    logger.info("API request: create art (multipart)")
    
    image_url = None
    if image:
        image_url = await save_image(image)
        
    data = form_data.to_art_create(image_url=image_url)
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
    
    
@router.post("/{art_id}/image", response_model=ArtResponse)
async def upload_art_image(
    art_id: int,
    image: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    image_url = await save_image(image)

    art = await db.get(Art, art_id)

    if not art:
        raise HTTPException(
            status_code=404,
            detail="Art not found"
        )

    art.image = image_url

    await db.commit()
    await db.refresh(art)

    return art
