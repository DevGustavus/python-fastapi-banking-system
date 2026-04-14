from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import criar_token_acesso
from app.db.session import obter_sessao_db
from app.schemas.auth import TokenAcesso
from app.schemas.user import UsuarioCriacao, UsuarioResposta
from app.services.user_service import ServicoUsuario

roteador = APIRouter(prefix="/autenticacao", tags=["Autenticacao"])
servico_usuario = ServicoUsuario()


@roteador.post(
    "/cadastrar",
    response_model=UsuarioResposta,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar usuario",
    description="Cria um novo usuario para acesso a API bancaria.",
)
async def cadastrar_usuario(
    dados: UsuarioCriacao,
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> UsuarioResposta:
    return await servico_usuario.cadastrar_usuario(sessao, dados)


@roteador.post(
    "/login",
    response_model=TokenAcesso,
    summary="Autenticar usuario",
    description="Realiza login e retorna token JWT de acesso.",
)
async def autenticar_usuario(
    formulario_login: Annotated[OAuth2PasswordRequestForm, Depends()],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> TokenAcesso:
    usuario = await servico_usuario.autenticar_usuario(
        sessao,
        email=formulario_login.username,
        senha=formulario_login.password,
    )
    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email ou senha invalidos",
        )

    token_acesso = criar_token_acesso(assunto=usuario.id)
    return TokenAcesso(access_token=token_acesso)
