"""Tablas de la base de datos (SQLAlchemy)."""
from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


def ahora():
    return datetime.now(timezone.utc)


class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    placa: Mapped[str] = mapped_column(String(10), unique=True, index=True)
    conductor: Mapped[str] = mapped_column(String(100))
    estado: Mapped[str] = mapped_column(String(20), default="activo")  # activo | inactivo

    posiciones: Mapped[list["Posicion"]] = relationship(
        back_populates="vehiculo", cascade="all, delete-orphan"
    )


class Posicion(Base):
    __tablename__ = "posiciones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    vehiculo_id: Mapped[int] = mapped_column(ForeignKey("vehiculos.id"), index=True)
    latitud: Mapped[float] = mapped_column(Float)
    longitud: Mapped[float] = mapped_column(Float)
    velocidad: Mapped[float] = mapped_column(Float, default=0)  # km/h
    fecha: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=ahora, index=True)

    vehiculo: Mapped[Vehiculo] = relationship(back_populates="posiciones")
