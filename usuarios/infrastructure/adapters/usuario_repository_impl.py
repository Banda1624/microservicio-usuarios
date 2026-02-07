from typing import List, Optional
from sqlalchemy.orm import Session
from infrastructure.database import SessionLocal, UsuarioDB
from domain.entities.usuario import Usuario
from application.ports.usuario_repository import UsuarioRepository


class UsuarioRepositoryImpl(UsuarioRepository):
    
    def __init__(self):
        self.db: Session = SessionLocal()
    
    def _to_entity(self, db_usuario: UsuarioDB) -> Usuario:
        return Usuario(
            idusuario=db_usuario.idusuario,
            nombre=db_usuario.nombre,
            email=db_usuario.email,
            telefono=db_usuario.telefono,
            fecha_registro=db_usuario.fecha_registro,
            activo=db_usuario.activo
        )
    
    def _to_db(self, usuario: Usuario) -> UsuarioDB:
        return UsuarioDB(
            idusuario=usuario.idusuario,
            nombre=usuario.nombre,
            email=usuario.email,
            telefono=usuario.telefono,
            fecha_registro=usuario.fecha_registro,
            activo=usuario.activo
        )
    
    def save(self, usuario: Usuario) -> Usuario:
        db_usuario = self._to_db(usuario)
        self.db.add(db_usuario)
        self.db.commit()
        self.db.refresh(db_usuario)
        return self._to_entity(db_usuario)
    
    def find_by_id(self, usuario_id: int) -> Optional[Usuario]:
        db_usuario = self.db.query(UsuarioDB).filter(
            UsuarioDB.idusuario == usuario_id,
            UsuarioDB.activo == True
        ).first()
        
        if db_usuario:
            return self._to_entity(db_usuario)
        return None
    
    def find_all(self) -> List[Usuario]:
        db_usuarios = self.db.query(UsuarioDB).filter(
            UsuarioDB.activo == True
        ).all()
        
        return [self._to_entity(u) for u in db_usuarios]
    
    def update(self, usuario: Usuario) -> Optional[Usuario]:
        db_usuario = self.db.query(UsuarioDB).filter(
            UsuarioDB.idusuario == usuario.idusuario
        ).first()
        
        if db_usuario:
            db_usuario.nombre = usuario.nombre
            db_usuario.email = usuario.email
            db_usuario.telefono = usuario.telefono
            self.db.commit()
            self.db.refresh(db_usuario)
            return self._to_entity(db_usuario)
        return None
    
    def delete(self, usuario_id: int) -> bool:
        db_usuario = self.db.query(UsuarioDB).filter(
            UsuarioDB.idusuario == usuario_id
        ).first()
        
        if db_usuario:
            # Soft delete
            db_usuario.activo = False
            self.db.commit()
            return True
        return False
    
    def find_by_email(self, email: str) -> Optional[Usuario]:
        db_usuario = self.db.query(UsuarioDB).filter(
            UsuarioDB.email == email,
            UsuarioDB.activo == True
        ).first()
        
        if db_usuario:
            return self._to_entity(db_usuario)
        return None