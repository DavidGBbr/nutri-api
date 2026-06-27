from app.controllers.v1 import nutritionist_controller
from fastapi import FastAPI

app = FastAPI(
    title="Nutri API",
    description="An API for managing nutritionists and clients",
    version="0.1.0",
)

app.include_router(nutritionist_controller.router, prefix="/api/v1")
