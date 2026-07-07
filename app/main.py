from fastapi import FastAPI

from app.api.upload import router as upload_router
from app.api.search import router as search_router
from app.api.booking import router as booking_router

from app.database.db import Base, engine
from app.database import models

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(upload_router)
app.include_router(search_router)
app.include_router(booking_router)


@app.get("/")
def home():
    return {"message": "PalmMind AI Assignment API"}