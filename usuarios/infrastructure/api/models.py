from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class UsuarioCreate(BaseModel):
    nombre: str
    email: EmailStr
    telefono: str


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[EmailStr] = None
    telefono: Optional[str] = None


class UsuarioResponse(BaseModel):
    idusuario: int
    nombre: str
    email: str
    telefono: str
    fecha_registro: datetime
    activo: bool
    
    class Config:
        from_attributes = True