# Listings schemas
from pydantic import BaseModel


class ListingResponse(BaseModel):
    listing_id: int
    title: str
    asking_price: int | None = None
    status: str
    street_address: str
    city: str
    rooms: float | None = None
    boarea: float | None = None
    monthly_fee: int | None = None