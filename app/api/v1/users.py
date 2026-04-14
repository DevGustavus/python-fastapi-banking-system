from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import obter_usuario_atual
from app.models.user import Usuario
from app.schemas.user import UsuarioResposta

roteador = APIRouter(prefix="/usuarios", tags=["Usuarios"])


@roteador.get(
    "/perfil",
    response_model=UsuarioResposta,
    summary="Obter perfil do usuario",
    description="Retorna os dados do usuario autenticado.",
)
async def obter_perfil_usuario(
    usuario_atual: Annotated[Usuario, Depends(obter_usuario_atual)],
) -> UsuarioResposta:
    return usuario_atual
