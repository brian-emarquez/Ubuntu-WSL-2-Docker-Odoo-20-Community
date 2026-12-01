"""CRUD de vehículos (unidades de reparto)."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Vehiculo
from ..schemas import VehiculoActualizar, VehiculoCrear, VehiculoSalida

router = APIRouter(prefix="/vehiculos", tags=["Vehículos"])


def obtener_o_404(db: Session, vehiculo_id: int) -> Vehiculo:
    vehiculo = db.get(Vehiculo, vehiculo_id)
    if not vehiculo:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return vehiculo


@router.post("", response_model=VehiculoSalida, status_code=status.HTTP_201_CREATED)
def crear_vehiculo(datos: VehiculoCrear, db: Session = Depends(get_db)):
    placa = datos.placa.upper()
    if db.scalar(select(Vehiculo).where(Vehiculo.placa == placa)):
        raise HTTPException(status_code=400, detail="La placa ya está registrada")
    vehiculo = Vehiculo(placa=placa, conductor=datos.conductor)
    db.add(vehiculo)
    db.commit()
    db.refresh(vehiculo)
    return vehiculo


@router.get("", response_model=list[VehiculoSalida])
def listar_vehiculos(estado: str | None = None, db: Session = Depends(get_db)):
    consulta = select(Vehiculo).order_by(Vehiculo.id)
    if estado:  # filtro opcional: /vehiculos?estado=activo
        consulta = consulta.where(Vehiculo.estado == estado)
    return db.scalars(consulta).all()


@router.get("/{vehiculo_id}", response_model=VehiculoSalida)
def ver_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    return obtener_o_404(db, vehiculo_id)


@router.patch("/{vehiculo_id}", response_model=VehiculoSalida)
def actualizar_vehiculo(vehiculo_id: int, datos: VehiculoActualizar, db: Session = Depends(get_db)):
    vehiculo = obtener_o_404(db, vehiculo_id)
    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(vehiculo, campo, valor)
    db.commit()
    db.refresh(vehiculo)
    return vehiculo


@router.delete("/{vehiculo_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    db.delete(obtener_o_404(db, vehiculo_id))
    db.commit()
