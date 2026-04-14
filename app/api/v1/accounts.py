from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import obter_usuario_atual
from app.db.session import obter_sessao_db
from app.models.user import Usuario
from app.schemas.account import ContaCriacao, ContaResposta
from app.services.account_service import ServicoConta

roteador = APIRouter(prefix="/contas", tags=["Contas"])
servico_conta = ServicoConta()


@roteador.post(
    "/",
    response_model=ContaResposta,
    status_code=status.HTTP_201_CREATED,
    summary="Criar conta corrente",
    description="Cria uma nova conta corrente para o usuario autenticado.",
)
async def criar_conta(
    dados: ContaCriacao,
    usuario_atual: Annotated[Usuario, Depends(obter_usuario_atual)],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> ContaResposta:
    return await servico_conta.criar_conta(sessao, usuario_atual, dados.moeda)


@roteador.get(
    "/minhas",
    response_model=list[ContaResposta],
    summary="Listar minhas contas",
    description="Lista todas as contas correntes do usuario autenticado.",
)
async def listar_minhas_contas(
    usuario_atual: Annotated[Usuario, Depends(obter_usuario_atual)],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> list[ContaResposta]:
    return await servico_conta.listar_contas_usuario(sessao, usuario_atual)
