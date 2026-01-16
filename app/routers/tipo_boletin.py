from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/tipos-boletin", tags=["tipos de boletín"])

@router.post("/", response_model=schemas.TipoBoletin, status_code=201)
def crear_tipo_boletin(tipo: schemas.TipoBoletinCreate, db: Session = Depends(get_db)):
    """Crear un nuevo tipo de boletín"""
    return crud.create_tipo_boletin(db, tipo)

@router.get("/", response_model=List[schemas.TipoBoletin])
def listar_tipos_boletin(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener lista de tipos de boletín"""
    return crud.get_tipos_boletin(db, skip=skip, limit=limit)

@router.get("/{tipo_id}", response_model=schemas.TipoBoletin)
def obtener_tipo_boletin(tipo_id: int, db: Session = Depends(get_db)):
    """Obtener un tipo de boletín por ID"""
    tipo = crud.get_tipo_boletin(db, tipo_id)
    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo de boletín no encontrado")
    return tipo

@router.put("/{tipo_id}", response_model=schemas.TipoBoletin)
def actualizar_tipo_boletin(
    tipo_id: int,
    tipo: schemas.TipoBoletinUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un tipo de boletín"""
    db_tipo = crud.update_tipo_boletin(db, tipo_id, tipo)
    if not db_tipo:
        raise HTTPException(status_code=404, detail="Tipo de boletín no encontrado")
    return db_tipo

@router.delete("/{tipo_id}", status_code=204)
def eliminar_tipo_boletin(tipo_id: int, db: Session = Depends(get_db)):
    """Eliminar un tipo de boletín"""
    success = crud.delete_tipo_boletin(db, tipo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Tipo de boletín no encontrado")
    return None