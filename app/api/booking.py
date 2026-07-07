from fastapi import APIRouter
from pydantic import BaseModel

from app.database.db import SessionLocal
from app.database.booking_crud import create_booking
from app.services.booking_service import extract_booking_details

router = APIRouter()


class BookingRequest(BaseModel):
    message: str


@router.post("/booking")
async def book_interview(request: BookingRequest):
    # Extract booking details using Gemini
    details = extract_booking_details(request.message)

    db = SessionLocal()

    booking = create_booking(
        db=db,
        name=details["name"],
        email=details["email"],
        date=details["date"],
        time=details["time"]
    )

    db.close()

    return {
        "message": "Interview booked successfully!",
        "booking": {
            "id": booking.id,
            "name": booking.name,
            "email": booking.email,
            "date": booking.date,
            "time": booking.time
        }
    }