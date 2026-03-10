from app.repositories import product_repo

def crear_pelicula(db,pelicula):
    return product_repo.crear_pelicula(db,pelicula)

def listar_peliculas(db):
    return product_repo.obtener_peliculas(db)