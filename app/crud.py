from sqlalchemy.orm import Session
from typing import List, Optional
from app import models, schemas

# ============ TIPO BOLETIN CRUD ============
def create_tipo_boletin(db: Session, tipo: schemas.TipoBoletinCreate) -> models.TipoBoletin:
    db_tipo = models.TipoBoletin(**tipo.dict())
    db.add(db_tipo)
    db.commit()
    db.refresh(db_tipo)
    return db_tipo

def get_tipo_boletin(db: Session, tipo_id: int) -> Optional[models.TipoBoletin]:
    return db.query(models.TipoBoletin).filter(models.TipoBoletin.id == tipo_id).first()

def get_tipos_boletin(db: Session, skip: int = 0, limit: int = 100) -> List[models.TipoBoletin]:
    return db.query(models.TipoBoletin).offset(skip).limit(limit).all()

def update_tipo_boletin(db: Session, tipo_id: int, tipo: schemas.TipoBoletinUpdate) -> Optional[models.TipoBoletin]:
    db_tipo = get_tipo_boletin(db, tipo_id)
    if not db_tipo:
        return None
    
    update_data = tipo.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_tipo, key, value)
    
    db.commit()
    db.refresh(db_tipo)
    return db_tipo

def delete_tipo_boletin(db: Session, tipo_id: int) -> bool:
    db_tipo = get_tipo_boletin(db, tipo_id)
    if not db_tipo:
        return False
    db.delete(db_tipo)
    db.commit()
    return True


# ============ BOLETIN CRUD ============
def create_boletin(db: Session, boletin: schemas.BoletinCreate) -> models.Boletin:
    db_boletin = models.Boletin(**boletin.dict())
    db.add(db_boletin)
    db.commit()
    db.refresh(db_boletin)
    return db_boletin

def get_boletin(db: Session, boletin_id: int) -> Optional[models.Boletin]:
    return db.query(models.Boletin).filter(models.Boletin.id == boletin_id).first()

def get_boletines(db: Session, skip: int = 0, limit: int = 100) -> List[models.Boletin]:
    return db.query(models.Boletin).offset(skip).limit(limit).all()

def get_boletines_by_tipo(db: Session, tipo_id: int) -> List[models.Boletin]:
    return db.query(models.Boletin).filter(models.Boletin.tipo_boletin == tipo_id).all()

def update_boletin(db: Session, boletin_id: int, boletin: schemas.BoletinUpdate) -> Optional[models.Boletin]:
    db_boletin = get_boletin(db, boletin_id)
    if not db_boletin:
        return None
    
    update_data = boletin.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_boletin, key, value)
    
    db.commit()
    db.refresh(db_boletin)
    return db_boletin

def delete_boletin(db: Session, boletin_id: int) -> bool:
    db_boletin = get_boletin(db, boletin_id)
    if not db_boletin:
        return False
    db.delete(db_boletin)
    db.commit()
    return True


# ============ CATEGORIA RESUMEN CRUD ============
def create_categoria(db: Session, categoria: schemas.CategoriaResumenCreate) -> models.CategoriaResumen:
    db_categoria = models.CategoriaResumen(**categoria.dict())
    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)
    return db_categoria

def get_categoria(db: Session, categoria_id: int) -> Optional[models.CategoriaResumen]:
    return db.query(models.CategoriaResumen).filter(models.CategoriaResumen.id == categoria_id).first()

def get_categorias(db: Session, skip: int = 0, limit: int = 100) -> List[models.CategoriaResumen]:
    return db.query(models.CategoriaResumen).offset(skip).limit(limit).all()

def update_categoria(db: Session, categoria_id: int, categoria: schemas.CategoriaResumenUpdate) -> Optional[models.CategoriaResumen]:
    db_categoria = get_categoria(db, categoria_id)
    if not db_categoria:
        return None
    
    update_data = categoria.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_categoria, key, value)
    
    db.commit()
    db.refresh(db_categoria)
    return db_categoria

def delete_categoria(db: Session, categoria_id: int) -> bool:
    db_categoria = get_categoria(db, categoria_id)
    if not db_categoria:
        return False
    db.delete(db_categoria)
    db.commit()
    return True


# ============ RESUMEN DOCUMENTO CRUD ============
def create_resumen(db: Session, resumen: schemas.ResumenDocumentoCreate) -> models.ResumenDocumento:
    db_resumen = models.ResumenDocumento(**resumen.dict())
    db.add(db_resumen)
    db.commit()
    db.refresh(db_resumen)
    return db_resumen

def get_resumen(db: Session, resumen_id: int) -> Optional[models.ResumenDocumento]:
    return db.query(models.ResumenDocumento).filter(models.ResumenDocumento.id == resumen_id).first()

def get_resumenes(db: Session, skip: int = 0, limit: int = 100) -> List[models.ResumenDocumento]:
    return db.query(models.ResumenDocumento).offset(skip).limit(limit).all()

def get_resumenes_by_boletin(db: Session, boletin_id: int) -> List[models.ResumenDocumento]:
    return db.query(models.ResumenDocumento).filter(models.ResumenDocumento.id_boletin == boletin_id).all()

def get_resumenes_by_categoria(db: Session, categoria_id: int) -> List[models.ResumenDocumento]:
    return db.query(models.ResumenDocumento).filter(models.ResumenDocumento.id_categoria == categoria_id).all()

def update_resumen(db: Session, resumen_id: int, resumen: schemas.ResumenDocumentoUpdate) -> Optional[models.ResumenDocumento]:
    db_resumen = get_resumen(db, resumen_id)
    if not db_resumen:
        return None
    
    update_data = resumen.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_resumen, key, value)
    
    db.commit()
    db.refresh(db_resumen)
    return db_resumen

def delete_resumen(db: Session, resumen_id: int) -> bool:
    db_resumen = get_resumen(db, resumen_id)
    if not db_resumen:
        return False
    db.delete(db_resumen)
    db.commit()
    return True