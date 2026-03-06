import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.art_repository import ArtRepository
from app.schemas.art_schema import ArtCreate, ArtUpdate

logger = structlog.get_logger()


class ArtService:

    @staticmethod
    async def create_art(db: AsyncSession, data: ArtCreate):
        logger.info("Service: create art")
        return await ArtRepository.create(db, data)


    @staticmethod
    async def get_all_arts(db: AsyncSession):
        logger.info("Service: get all arts")
        return await ArtRepository.get_all(db)


    @staticmethod
    async def get_art_by_id(db: AsyncSession, art_id: int):
        logger.info("Service: get art", art_id=art_id)
        return await ArtRepository.get_by_id(db, art_id)


    @staticmethod
    async def update_art(db: AsyncSession, art_id: int, data: ArtUpdate):

        logger.info("Service: update art", art_id=art_id)

        art = await ArtRepository.get_by_id(db, art_id)

        if not art:
            logger.warning("Service: art not found", art_id=art_id)
            return None

        return await ArtRepository.update(db, art, data)


    @staticmethod
    async def delete_art(db: AsyncSession, art_id: int):

        logger.info("Service: delete art", art_id=art_id)

        art = await ArtRepository.get_by_id(db, art_id)

        if not art:
            logger.warning("Service: art not found", art_id=art_id)
            return None

        await ArtRepository.delete(db, art)

        return {"message": "Art deleted"}