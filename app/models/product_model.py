from sqlalchemy import Column,Integer,String
from app.core.database import Base

class Pelicula(Base):
    __tablename__="peliculas"

    id=Column(Integer,primary_key=True,index=True)
    titulo=Column(String(100))
    director=Column(String(100))
    anio=Column(Integer)