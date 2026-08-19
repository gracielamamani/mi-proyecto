from typing import Optional

from pydantic import BaseModel, EmailStr
from sqlmodel import Field, SQLModel


# Esquema para recibir y validar los datos del usuario
class UsuarioCreateSchema(BaseModel):
    nombre: str
    email: EmailStr
    password_plana: str


# Modelo que representa al usuario en la base de datos
class UsuarioDB(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    email: str = Field(unique=True)
    hashed_password: str