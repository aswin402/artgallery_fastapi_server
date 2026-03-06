from fastapi import APIRouter

from app.routes.art_route import router as art_router
api_router = APIRouter()

api_router.include_router(art_router)
