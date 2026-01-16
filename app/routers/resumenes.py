from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/resumenes", tags=["resumenes"])

@router.post("/", response_model=schemas.ResumenDocumento, status_code=201)
def crear_resumen(resumen: schemas.ResumenDocumentoCreate, db: Session = Depends(get_db)):
    """Crear un nuevo resumen de documento"""
    # Verificar que exista el boletín
    boletin = crud.get_boletin(db, resumen.id_boletin)
    if not boletin:
        raise HTTPException(status_code=404, detail="Boletín no encontrado")
    
    # Verificar que exista la categoría
    categoria = crud.get_categoria(db, resumen.id_categoria)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    
    return crud.create_resumen(db, resumen)

@router.get("/", response_model=List[schemas.ResumenDocumentoConRelaciones])
def listar_resumenes(
    skip: int = 0,
    limit: int = 100,
    boletin_id: Optional[int] = Query(None, description="Filtrar por ID de boletín"),
    categoria_id: Optional[int] = Query(None, description="Filtrar por ID de categoría"),
    db: Session = Depends(get_db)
):
    """Obtener lista de resúmenes con filtros opcionales"""
    if boletin_id:
        return crud.get_resumenes_by_boletin(db, boletin_id)
    elif categoria_id:
        return crud.get_resumenes_by_categoria(db, categoria_id)
    else:
        return crud.get_resumenes(db, skip=skip, limit=limit)

@router.get("/{resumen_id}", response_model=schemas.ResumenDocumentoConRelaciones)
def obtener_resumen(resumen_id: int, db: Session = Depends(get_db)):
    """Obtener un resumen por ID"""
    resumen = crud.get_resumen(db, resumen_id)
    if not resumen:
        raise HTTPException(status_code=404, detail="Resumen no encontrado")
    return resumen

@router.put("/{resumen_id}", response_model=schemas.ResumenDocumento)
def actualizar_resumen(
    resumen_id: int,
    resumen: schemas.ResumenDocumentoUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un resumen"""
    # Si se actualiza el boletín o categoría, verificar que existan
    if resumen.id_boletin is not None:
        boletin = crud.get_boletin(db, resumen.id_boletin)
        if not boletin:
            raise HTTPException(status_code=404, detail="Boletín no encontrado")
    
    if resumen.id_categoria is not None:
        categoria = crud.get_categoria(db, resumen.id_categoria)
        if not categoria:
            raise HTTPException(status_code=404, detail="Categoría no encontrada")
    
    db_resumen = crud.update_resumen(db, resumen_id, resumen)
    if not db_resumen:
        raise HTTPException(status_code=404, detail="Resumen no encontrado")
    return db_resumen

@router.delete("/{resumen_id}", status_code=204)
def eliminar_resumen(resumen_id: int, db: Session = Depends(get_db)):
    """Eliminar un resumen"""
    success = crud.delete_resumen(db, resumen_id)
    if not success:
        raise HTTPException(status_code=404, detail="Resumen no encontrado")
    return None