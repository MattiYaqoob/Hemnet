
from fastapi import APIRouter, status

from app.schemas.listings.listings_schemas import ListingResponse
from app.repositories.listings.listing_repositories import get_active_listings


router = APIRouter(prefix="/listings", tags=["listings"])


@router.get("", response_model=list[ListingResponse], status_code=status.HTTP_200_OK)
def get_listings():
    return get_active_listings()
