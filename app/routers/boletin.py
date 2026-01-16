from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/boletines", tags=["boletines"])

@router.post("/", response_model=schemas.BoletinConTipo, status_code=201)
def crear_boletin(boletin: schemas.BoletinCreate, db: Session = Depends(get_db)):
    """Crear un nuevo boletín"""
    # Verificar que exista el tipo de boletín
    tipo = crud.get_tipo_boletin(db, boletin.tipo_boletin)
    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo de boletín no encontrado")
    
    return crud.create_boletin(db, boletin)

@router.get("/", response_model=List[schemas.BoletinConTipo])
def listar_boletines(
    skip: int = 0, 
    limit: int = 100,
    tipo_id: Optional[int] = Query(None, description="Filtrar por tipo de boletín"),
    db: Session = Depends(get_db)
):
    """Obtener lista de boletines"""
    if tipo_id:
        return crud.get_boletines_by_tipo(db, tipo_id)
    return crud.get_boletines(db, skip=skip, limit=limit)

@router.get("/{boletin_id}", response_model=schemas.BoletinConTipo)
def obtener_boletin(boletin_id: int, db: Session = Depends(get_db)):
    """Obtener un boletín por ID"""
    boletin = crud.get_boletin(db, boletin_id)
    if not boletin:
        raise HTTPException(status_code=404, detail="Boletín no encontrado")
    return boletin

@router.get("/{boletin_id}/completo", response_model=schemas.BoletinConResumenes)
def obtener_boletin_completo(boletin_id: int, db: Session = Depends(get_db)):
    """Obtener un boletín con todos sus resúmenes"""
    boletin = crud.get_boletin(db, boletin_id)
    if not boletin:
        raise HTTPException(status_code=404, detail="Boletín no encontrado")
    return boletin

@router.put("/{boletin_id}", response_model=schemas.BoletinConTipo)
def actualizar_boletin(
    boletin_id: int,
    boletin: schemas.BoletinUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un boletín"""
    # Si se actualiza el tipo, verificar que exista
    if boletin.tipo_boletin is not None:
        tipo = crud.get_tipo_boletin(db, boletin.tipo_boletin)
        if not tipo:
            raise HTTPException(status_code=404, detail="Tipo de boletín no encontrado")
    
    db_boletin = crud.update_boletin(db, boletin_id, boletin)
    if not db_boletin:
        raise HTTPException(status_code=404, detail="Boletín no encontrado")
    return db_boletin

@router.delete("/{boletin_id}", status_code=204)
def eliminar_boletin(boletin_id: int, db: Session = Depends(get_db)):
    """Eliminar un boletín"""
    success = crud.delete_boletin(db, boletin_id)
    if not success:
        raise HTTPException(status_code=404, detail="Boletín no encontrado")
    return None