from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class TipoBoletin(Base):
    __tablename__ = 'tipo_boletin'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(255), nullable=False)
    observacion = Column(String(255), nullable=False)

    # Relación con boletines
    boletines = relationship("Boletin", back_populates="tipo")


class Boletin(Base):
    __tablename__ = 'boletin'

    id = Column(Integer, primary_key=True, autoincrement=True)
    tipo_boletin = Column(Integer, ForeignKey('tipo_boletin.id'), nullable=False)
    fecha = Column(Date, nullable=False)
    edicion = Column(Integer, nullable=False)

    # Relaciones
    tipo = relationship("TipoBoletin", back_populates="boletines")
    resumenes = relationship("ResumenDocumento", back_populates="boletin", cascade="all, delete-orphan")


class CategoriaResumen(Base):
    __tablename__ = 'categorias_resumen'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    abreviatura = Column(String(20), nullable=False)

    # Relación con resúmenes
    resumenes = relationship("ResumenDocumento", back_populates="categoria")


class ResumenDocumento(Base):
    __tablename__ = 'resumen_documentos'

    id = Column(Integer, primary_key=True, autoincrement=True)
    contenido = Column(Text, nullable=False)
    fecha = Column(Date, nullable=False)
    id_categoria = Column(Integer, ForeignKey('categorias_resumen.id', onupdate='CASCADE'), nullable=False)
    id_boletin = Column(Integer, ForeignKey('boletin.id', ondelete='CASCADE', onupdate='CASCADE'), nullable=False)

    # Relaciones
    categoria = relationship("CategoriaResumen", back_populates="resumenes")
    boletin = relationship("Boletin", back_populates="resumenes")