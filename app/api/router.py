from fastapi import APIRouter

from app.routers.user.user_router import router as user_router
from app.routers.user.auth_router import router as auth_router
from app.routers.admin.admin_router import router as admin_router
from app.routers.listings.listings_router import router as listings_router





api_router = APIRouter()
api_router.include_router(user_router)

#login router
api_router.include_router(auth_router)


#admin router
api_router.include_router(admin_router)


#Listings
api_router.include_router(listings_router)

@api_router.get("/health")
def health():
    return {"status": "ok"}