from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_tables
from app.routers import boletin, categorias, resumenes, tipo_boletin

# Crear tablas al iniciar (opcional, puedes comentar si ya existen)
create_tables()

# Crear aplicación FastAPI
app = FastAPI(
    title="API Boletín Municipal",
    description="API REST para gestión de boletines y resúmenes de documentos",
    version="1.0.0"
)

# Configurar CORS para Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Puertos comunes de Next.js
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(tipo_boletin.router)
app.include_router(boletin.router)
app.include_router(categorias.router)
app.include_router(resumenes.router)

# Ruta raíz
@app.get("/")
def root():
    return {
        "mensaje": "API Boletín Municipal",
        "version": "1.0.0",
        "endpoints": {
            "tipos_boletin": "/tipos-boletin",
            "boletines": "/boletines",
            "categorias": "/categorias",
            "resumenes": "/resumenes",
            "docs": "/docs"
        }
    }

# Endpoint de salud
@app.get("/health")
def health_check():
    return {"status": "ok"}