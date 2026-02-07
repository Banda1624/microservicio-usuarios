from fastapi import APIRouter, HTTPException, Depends
from typing import List
from infrastructure.api.models import UsuarioCreate, UsuarioUpdate, UsuarioResponse
from application.services.usuario_service import UsuarioService
from infrastructure.adapters.usuario_repository_impl import UsuarioRepositoryImpl

router = APIRouter(prefix="/usuarios", tags=["usuarios"])

# Dependency
def get_usuario_service():
    repository = UsuarioRepositoryImpl()
    return UsuarioService(repository)


@router.post("/", response_model=UsuarioResponse, status_code=201)
def crear_usuario(
    usuario_data: UsuarioCreate,
    service: UsuarioService = Depends(get_usuario_service)
):
    try:
        usuario = service.crear_usuario(
            nombre=usuario_data.nombre,
            email=usuario_data.email,
            telefono=usuario_data.telefono
        )
        return usuario
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error interno del servidor")


@router.get("/", response_model=List[UsuarioResponse])
def obtener_usuarios(
    service: UsuarioService = Depends(get_usuario_service)
):
    return service.obtener_todos_usuarios()


@router.get("/{usuario_id}", response_model=UsuarioResponse)
def obtener_usuario(
    usuario_id: int,
    service: UsuarioService = Depends(get_usuario_service)
):
    usuario = service.obtener_usuario(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@router.put("/{usuario_id}", response_model=UsuarioResponse)
def actualizar_usuario(
    usuario_id: int,
    usuario_data: UsuarioUpdate,
    service: UsuarioService = Depends(get_usuario_service)
):
    try:
        usuario = service.actualizar_usuario(
            usuario_id=usuario_id,
            nombre=usuario_data.nombre,
            email=usuario_data.email,
            telefono=usuario_data.telefono
        )
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return usuario
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{usuario_id}", status_code=204)
def eliminar_usuario(
    usuario_id: int,
    service: UsuarioService = Depends(get_usuario_service)
):
    success = service.eliminar_usuario(usuario_id)
    if not success:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return None