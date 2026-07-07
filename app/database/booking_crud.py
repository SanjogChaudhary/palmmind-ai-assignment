from sqlalchemy.orm import Session

from app.database.models import Booking


def create_booking(
    db: Session,
    name: str,
    email: str,
    date: str,
    time: str
):
    booking = Booking(
        name=name,
        email=email,
        date=date,
        time=time
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking