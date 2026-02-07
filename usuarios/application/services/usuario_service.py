from typing import List, Optional
from domain.entities.usuario import Usuario
from application.ports.usuario_repository import UsuarioRepository


class UsuarioService:
    
    def __init__(self, usuario_repository: UsuarioRepository):
        self.usuario_repository = usuario_repository
    
    def crear_usuario(self, nombre: str, email: str, telefono: str) -> Usuario:
        # Validar email único
        if self.usuario_repository.find_by_email(email):
            raise ValueError("El email ya está registrado")
        
        usuario = Usuario(
            nombre=nombre,
            email=email,
            telefono=telefono
        )
        
        return self.usuario_repository.save(usuario)
    
    def obtener_usuario(self, usuario_id: int) -> Optional[Usuario]:
        return self.usuario_repository.find_by_id(usuario_id)
    
    def obtener_todos_usuarios(self) -> List[Usuario]:
        return self.usuario_repository.find_all()
    
    def actualizar_usuario(self, usuario_id: int, nombre: Optional[str] = None, 
                          email: Optional[str] = None, telefono: Optional[str] = None) -> Optional[Usuario]:
        usuario = self.usuario_repository.find_by_id(usuario_id)
        
        if not usuario:
            return None
        
        if nombre:
            usuario.nombre = nombre
        if email:
            # Validar email único si cambia
            existing = self.usuario_repository.find_by_email(email)
            if existing and existing.idusuario != usuario_id:
                raise ValueError("El email ya está registrado")
            usuario.email = email
        if telefono:
            usuario.telefono = telefono
        
        return self.usuario_repository.update(usuario)
    
    def eliminar_usuario(self, usuario_id: int) -> bool:
        return self.usuario_repository.delete(usuario_id)