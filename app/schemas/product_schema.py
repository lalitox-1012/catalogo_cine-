from pydantic import BaseModel

class PeliculaCreate(BaseModel):
    titulo:str
    director:str
    anio:int

class PeliculaResponse(PeliculaCreate):
    id:int

    class Config:
        orm_mode=True