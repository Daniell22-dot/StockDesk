from fastapi import APIRouter

from stockdesk_backend.api.controllers.health_controller import router as health_router

api_router = APIRouter()
api_router.include_router(health_router)
