from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.schemas.product_schema import PeliculaCreate,PeliculaResponse
from app.services import product_service
from app.core.database import SessionLocal

router=APIRouter()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/peliculas",response_model=PeliculaResponse)
def crear_pelicula(pelicula:PeliculaCreate,db:Session=Depends(get_db)):
    return product_service.crear_pelicula(db,pelicula)

@router.get("/peliculas")
def obtener_peliculas(db:Session=Depends(get_db)):
    return product_service.listar_peliculas(db)