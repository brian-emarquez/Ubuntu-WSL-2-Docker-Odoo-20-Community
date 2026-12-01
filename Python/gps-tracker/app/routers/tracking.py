"""Seguimiento GPS: recibir posiciones, última ubicación e historial (ruta)."""
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Posicion, Vehiculo
from ..schemas import PosicionCrear, PosicionSalida, UltimaPosicion, VehiculoSalida
from .vehiculos import obtener_o_404

router = APIRouter(tags=["Tracking GPS"])


@router.post(
    "/vehiculos/{vehiculo_id}/posiciones",
    response_model=PosicionSalida,
    status_code=status.HTTP_201_CREATED,
)
def registrar_posicion(vehiculo_id: int, datos: PosicionCrear, db: Session = Depends(get_db)):
    """El GPS / celular del conductor llama a este endpoint cada X segundos."""
    vehiculo = obtener_o_404(db, vehiculo_id)
    if vehiculo.estado != "activo":
        raise HTTPException(status_code=400, detail="El vehículo está inactivo")
    posicion = Posicion(vehiculo_id=vehiculo_id, **datos.model_dump())
    db.add(posicion)
    db.commit()
    db.refresh(posicion)
    return posicion


@router.get("/vehiculos/{vehiculo_id}/ruta", response_model=list[PosicionSalida])
def ver_ruta(
    vehiculo_id: int,
    desde: datetime | None = Query(None, description="Ej: 2026-11-30T08:00:00"),
    hasta: datetime | None = None,
    limite: int = Query(500, le=5000),
    db: Session = Depends(get_db),
):
    """Historial de posiciones en orden cronológico (para dibujar el recorrido)."""
    obtener_o_404(db, vehiculo_id)
    consulta = select(Posicion).where(Posicion.vehiculo_id == vehiculo_id)
    if desde:
        consulta = consulta.where(Posicion.fecha >= desde)
    if hasta:
        consulta = consulta.where(Posicion.fecha <= hasta)
    consulta = consulta.order_by(Posicion.fecha.desc()).limit(limite)
    return list(reversed(db.scalars(consulta).all()))


@router.get("/tracking/en-vivo", response_model=list[UltimaPosicion])
def en_vivo(db: Session = Depends(get_db)):
    """Última posición conocida de cada vehículo activo (lo que pinta el mapa)."""
    ultimo_id = (
        select(Posicion.vehiculo_id, func.max(Posicion.id).label("pid"))
        .group_by(Posicion.vehiculo_id)
        .subquery()
    )
    filas = db.execute(
        select(Vehiculo, Posicion)
        .outerjoin(ultimo_id, ultimo_id.c.vehiculo_id == Vehiculo.id)
        .outerjoin(Posicion, Posicion.id == ultimo_id.c.pid)
        .where(Vehiculo.estado == "activo")
        .order_by(Vehiculo.id)
    ).all()
    return [
        UltimaPosicion(
            vehiculo=VehiculoSalida.model_validate(v),
            posicion=PosicionSalida.model_validate(p) if p else None,
        )
        for v, p in filas
    ]
