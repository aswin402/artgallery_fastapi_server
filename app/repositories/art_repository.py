import structlog
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.art import Art
from app.schemas.art_schema import ArtCreate, ArtUpdate

logger = structlog.get_logger()


class ArtRepository:

    @staticmethod
    async def create(db: AsyncSession, art_data: ArtCreate) -> Art:
        try:
            logger.info("Creating art", data=art_data.model_dump())

            db_art = Art(**art_data.model_dump())

            db.add(db_art)
            await db.commit()
            await db.refresh(db_art)

            logger.info("Art created successfully", art_id=db_art.id)

            return db_art

        except Exception as e:
            logger.error("Error creating art", error=str(e))
            raise


    @staticmethod
    async def get_all(db: AsyncSession):
        try:
            logger.info("Fetching all arts")

            result = await db.execute(select(Art))
            arts = result.scalars().all()

            logger.info("Arts fetched", count=len(arts))

            return arts

        except Exception as e:
            logger.error("Error fetching arts", error=str(e))
            raise


    @staticmethod
    async def get_by_id(db: AsyncSession, art_id: int):
        try:
            logger.info("Fetching art", art_id=art_id)

            result = await db.execute(select(Art).where(Art.id == art_id))
            art = result.scalar_one_or_none()

            if art:
                logger.info("Art found", art_id=art_id)
            else:
                logger.warning("Art not found", art_id=art_id)

            return art

        except Exception as e:
            logger.error("Error fetching art", art_id=art_id, error=str(e))
            raise


    @staticmethod
    async def update(db: AsyncSession, db_art: Art, art_data: ArtUpdate):
        try:
            logger.info("Updating art", art_id=db_art.id)

            update_data = art_data.model_dump(exclude_unset=True)

            for key, value in update_data.items():
                setattr(db_art, key, value)

            await db.commit()
            await db.refresh(db_art)

            logger.info("Art updated successfully", art_id=db_art.id)

            return db_art

        except Exception as e:
            logger.error("Error updating art", art_id=db_art.id, error=str(e))
            raise


    @staticmethod
    async def delete(db: AsyncSession, db_art: Art):
        try:
            logger.info("Deleting art", art_id=db_art.id)

            await db.delete(db_art)
            await db.commit()

            logger.info("Art deleted", art_id=db_art.id)

        except Exception as e:
            logger.error("Error deleting art", art_id=db_art.id, error=str(e))
            raise