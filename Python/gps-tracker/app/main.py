"""Punto de entrada de la aplicación."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from .database import Base, engine
from .routers import tracking, vehiculos

# Crea las tablas si no existen (en un proyecto grande se usa Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GPS Tracker - Unidades de reparto",
    description="Seguimiento GPS de vehículos en tiempo real",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # en producción: pon solo tus dominios
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vehiculos.router)
app.include_router(tracking.router)
app.mount("/mapa", StaticFiles(directory="static", html=True), name="mapa")


@app.get("/", include_in_schema=False)
def inicio():
    return RedirectResponse("/docs")


@app.get("/salud", tags=["Sistema"])
def salud():
    return {"estado": "ok"}
