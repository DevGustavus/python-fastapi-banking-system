from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decodificar_token_acesso
from app.db.session import obter_sessao_db
from app.models.user import Usuario
from app.services.user_service import ServicoUsuario

esquema_oauth2 = OAuth2PasswordBearer(tokenUrl="/api/v1/autenticacao/login")
servico_usuario = ServicoUsuario()


async def obter_usuario_atual(
    token: Annotated[str, Depends(esquema_oauth2)],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> Usuario:
    excecao_credenciais = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Nao foi possivel validar as credenciais",
        headers={"WWW-Authenticate": "Bearer"},
    )

    dados_token = decodificar_token_acesso(token)
    if dados_token is None:
        raise excecao_credenciais

    id_usuario = dados_token.get("sub")
    if not id_usuario:
        raise excecao_credenciais

    usuario = await servico_usuario.obter_usuario_por_id(sessao, id_usuario)
    if usuario is None:
        raise excecao_credenciais

    return usuario
