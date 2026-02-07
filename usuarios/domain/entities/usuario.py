from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Usuario:
    idusuario: Optional[int] = None
    nombre: str = ""
    email: str = ""
    telefono: str = ""  # Atributo adicional
    fecha_registro: Optional[datetime] = None
    activo: bool = True
    
    def __post_init__(self):
        if self.fecha_registro is None:
            self.fecha_registro = datetime.now()