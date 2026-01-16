from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/categorias", tags=["categorias"])

@router.post("/", response_model=schemas.CategoriaResumen, status_code=201)
def crear_categoria(categoria: schemas.CategoriaResumenCreate, db: Session = Depends(get_db)):
    """Crear una nueva categoría de resumen"""
    return crud.create_categoria(db, categoria)

@router.get("/", response_model=List[schemas.CategoriaResumen])
def listar_categorias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener lista de categorías"""
    return crud.get_categorias(db, skip=skip, limit=limit)

@router.get("/{categoria_id}", response_model=schemas.CategoriaResumen)
def obtener_categoria(categoria_id: int, db: Session = Depends(get_db)):
    """Obtener una categoría por ID"""
    categoria = crud.get_categoria(db, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria

@router.put("/{categoria_id}", response_model=schemas.CategoriaResumen)
def actualizar_categoria(
    categoria_id: int,
    categoria: schemas.CategoriaResumenUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar una categoría"""
    db_categoria = crud.update_categoria(db, categoria_id, categoria)
    if not db_categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return db_categoria

@router.delete("/{categoria_id}", status_code=204)
def eliminar_categoria(categoria_id: int, db: Session = Depends(get_db)):
    """Eliminar una categoría"""
    success = crud.delete_categoria(db, categoria_id)
    if not success:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return None