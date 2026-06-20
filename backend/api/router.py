from fastapi import APIRouter
from backend.api.routes import admin, auth, media, translations, users

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(translations.router)
api_router.include_router(media.router)
api_router.include_router(admin.router)
