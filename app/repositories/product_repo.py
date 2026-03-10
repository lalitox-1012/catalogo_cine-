from sqlalchemy.orm import Session
from app.models.product_model import Pelicula

def crear_pelicula(db: Session, pelicula):
    nueva = Pelicula(
        titulo=pelicula.titulo,
        director=pelicula.director,
        anio=pelicula.anio
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


def obtener_peliculas(db: Session):
    return db.query(Pelicula).all()