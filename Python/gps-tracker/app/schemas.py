"""Esquemas Pydantic: validan lo que ENTRA y definen lo que SALE de la API."""
from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict, Field, field_validator


# ---------- Vehículos ----------
class VehiculoCrear(BaseModel):
    placa: str = Field(min_length=6, max_length=10, examples=["V1A-123"])
    conductor: str = Field(min_length=2, examples=["Juan Pérez"])


class VehiculoActualizar(BaseModel):
    conductor: str | None = None
    estado: str | None = Field(default=None, pattern="^(activo|inactivo)$")


class VehiculoSalida(BaseModel):
    model_config = ConfigDict(from_attributes=True)  # permite leer objetos SQLAlchemy

    id: int
    placa: str
    conductor: str
    estado: str


# ---------- Posiciones GPS ----------
class PosicionCrear(BaseModel):
    latitud: float = Field(ge=-90, le=90, examples=[-16.3989])
    longitud: float = Field(ge=-180, le=180, examples=[-71.5350])
    velocidad: float = Field(default=0, ge=0, le=300, examples=[35.5])


class PosicionSalida(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vehiculo_id: int
    latitud: float
    longitud: float
    velocidad: float
    fecha: datetime

    @field_validator("fecha")
    @classmethod
    def asegurar_utc(cls, valor: datetime) -> datetime:
        # SQLite no guarda la zona horaria; la marcamos como UTC
        return valor if valor.tzinfo else valor.replace(tzinfo=timezone.utc)


class UltimaPosicion(BaseModel):
    """Lo que necesita el mapa: el vehículo y dónde está ahora."""
    vehiculo: VehiculoSalida
    posicion: PosicionSalida | None
