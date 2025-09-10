from fastapi import FastAPI
from .reservas import router as reservas_router

def include_routers(app: FastAPI):
    app.include_router(reservas_router, prefix="/api")
