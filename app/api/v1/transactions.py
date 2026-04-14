from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import obter_usuario_atual
from app.db.session import obter_sessao_db
from app.models.user import Usuario
from app.schemas.transaction import (
    RequisicaoDeposito,
    RequisicaoSaque,
    RequisicaoTransferencia,
    TransacaoResposta,
)
from app.services.transaction_service import ServicoTransacao

roteador = APIRouter(prefix="/transacoes", tags=["Transacoes"])
servico_transacao = ServicoTransacao()


@roteador.post(
    "/deposito",
    response_model=TransacaoResposta,
    summary="Registrar deposito",
    description="Registra um deposito em conta corrente do usuario autenticado.",
)
async def registrar_deposito(
    dados: RequisicaoDeposito,
    usuario_atual: Annotated[Usuario, Depends(obter_usuario_atual)],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> TransacaoResposta:
    return await servico_transacao.registrar_deposito(sessao, usuario_atual, dados)


@roteador.post(
    "/saque",
    response_model=TransacaoResposta,
    summary="Registrar saque",
    description="Registra um saque validando saldo disponivel na conta.",
)
async def registrar_saque(
    dados: RequisicaoSaque,
    usuario_atual: Annotated[Usuario, Depends(obter_usuario_atual)],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> TransacaoResposta:
    return await servico_transacao.registrar_saque(sessao, usuario_atual, dados)


@roteador.post(
    "/transferencia",
    response_model=TransacaoResposta,
    summary="Registrar transferencia",
    description="Transfere saldo entre contas correntes com validacoes de saldo e destino.",
)
async def registrar_transferencia(
    dados: RequisicaoTransferencia,
    usuario_atual: Annotated[Usuario, Depends(obter_usuario_atual)],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> TransacaoResposta:
    return await servico_transacao.registrar_transferencia(sessao, usuario_atual, dados)


@roteador.get(
    "/contas/{id_conta}/extrato",
    response_model=list[TransacaoResposta],
    summary="Exibir extrato",
    description="Retorna todas as transacoes vinculadas a uma conta corrente.",
)
async def exibir_extrato(
    id_conta: str,
    usuario_atual: Annotated[Usuario, Depends(obter_usuario_atual)],
    sessao: Annotated[AsyncSession, Depends(obter_sessao_db)],
) -> list[TransacaoResposta]:
    return await servico_transacao.exibir_extrato(sessao, usuario_atual, id_conta)
