from fastapi import APIRouter

from app.routers.user.user_router import router as user_router

api_router = APIRouter()
api_router.include_router(user_router)


@api_router.get("/health")
def health():
    return {"status": "ok"}