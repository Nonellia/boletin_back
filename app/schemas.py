from pydantic import BaseModel
from datetime import date
from typing import Optional, List

# ============ TIPO BOLETIN ============
class TipoBoletinBase(BaseModel):
    nombre: str
    observacion: str

class TipoBoletinCreate(TipoBoletinBase):
    pass

class TipoBoletinUpdate(BaseModel):
    nombre: Optional[str] = None
    observacion: Optional[str] = None

class TipoBoletin(TipoBoletinBase):
    id: int
    
    class Config:
        from_attributes = True


# ============ BOLETIN ============
class BoletinBase(BaseModel):
    tipo_boletin: int
    fecha: date
    edicion: int

class BoletinCreate(BoletinBase):
    pass

class BoletinUpdate(BaseModel):
    tipo_boletin: Optional[int] = None
    fecha: Optional[date] = None
    edicion: Optional[int] = None

class Boletin(BoletinBase):
    id: int
    
    class Config:
        from_attributes = True


# ============ CATEGORIA RESUMEN ============
class CategoriaResumenBase(BaseModel):
    nombre: str
    abreviatura: str

class CategoriaResumenCreate(CategoriaResumenBase):
    pass

class CategoriaResumenUpdate(BaseModel):
    nombre: Optional[str] = None
    abreviatura: Optional[str] = None

class CategoriaResumen(CategoriaResumenBase):
    id: int
    
    class Config:
        from_attributes = True


# ============ RESUMEN DOCUMENTO ============
class ResumenDocumentoBase(BaseModel):
    contenido: str
    fecha: date
    id_categoria: int
    id_boletin: int

class ResumenDocumentoCreate(ResumenDocumentoBase):
    pass

class ResumenDocumentoUpdate(BaseModel):
    contenido: Optional[str] = None
    fecha: Optional[date] = None
    id_categoria: Optional[int] = None
    id_boletin: Optional[int] = None

class ResumenDocumento(ResumenDocumentoBase):
    id: int
    
    class Config:
        from_attributes = True


# ============ SCHEMAS CON RELACIONES ============
class BoletinConTipo(Boletin):
    tipo: Optional[TipoBoletin] = None
    
    class Config:
        from_attributes = True

class ResumenDocumentoConRelaciones(ResumenDocumento):
    categoria: Optional[CategoriaResumen] = None
    boletin: Optional[BoletinConTipo] = None
    
    class Config:
        from_attributes = True

class BoletinConResumenes(BoletinConTipo):
    resumenes: List[ResumenDocumentoConRelaciones] = []
    
    class Config:
        from_attributes = True