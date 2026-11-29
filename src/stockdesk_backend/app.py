from fastapi import FastAPI

from stockdesk_backend.api.router import api_router


def create_app() -> FastAPI:
    application = FastAPI(title="StockDesk Buni Backend", version="0.1.0")
    application.include_router(api_router)
    return application
