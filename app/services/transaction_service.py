from decimal import Decimal, ROUND_HALF_UP

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.transaction import TipoTransacao, Transacao
from app.models.user import Usuario
from app.repositories.account_repository import RepositorioConta
from app.repositories.transaction_repository import RepositorioTransacao
from app.schemas.transaction import (
    RequisicaoDeposito,
    RequisicaoSaque,
    RequisicaoTransferencia,
)
from app.services.account_service import ServicoConta


class ServicoTransacao:
    def __init__(
        self,
        repositorio_conta: RepositorioConta | None = None,
        repositorio_transacao: RepositorioTransacao | None = None,
        servico_conta: ServicoConta | None = None,
    ) -> None:
        self.repositorio_conta = repositorio_conta or RepositorioConta()
        self.repositorio_transacao = repositorio_transacao or RepositorioTransacao()
        self.servico_conta = servico_conta or ServicoConta(self.repositorio_conta)

    async def registrar_deposito(
        self,
        sessao: AsyncSession,
        usuario: Usuario,
        dados: RequisicaoDeposito,
    ) -> Transacao:
        conta = await self.servico_conta.obter_conta_do_usuario(
            sessao,
            dados.conta_id,
            usuario,
        )
        valor = self._normalizar_valor(dados.valor)

        conta.saldo += valor
        await self.repositorio_conta.atualizar(sessao, conta)

        transacao = Transacao(
            conta_id=conta.id,
            tipo_transacao=TipoTransacao.DEPOSITO,
            valor=valor,
            descricao=dados.descricao,
        )
        await self.repositorio_transacao.criar(sessao, transacao)
        await sessao.commit()
        return transacao

    async def registrar_saque(
        self,
        sessao: AsyncSession,
        usuario: Usuario,
        dados: RequisicaoSaque,
    ) -> Transacao:
        conta = await self.servico_conta.obter_conta_do_usuario(
            sessao,
            dados.conta_id,
            usuario,
        )
        valor = self._normalizar_valor(dados.valor)

        if conta.saldo < valor:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Saldo insuficiente",
            )

        conta.saldo -= valor
        await self.repositorio_conta.atualizar(sessao, conta)

        transacao = Transacao(
            conta_id=conta.id,
            tipo_transacao=TipoTransacao.SAQUE,
            valor=valor,
            descricao=dados.descricao,
        )
        await self.repositorio_transacao.criar(sessao, transacao)
        await sessao.commit()
        return transacao

    async def registrar_transferencia(
        self,
        sessao: AsyncSession,
        usuario: Usuario,
        dados: RequisicaoTransferencia,
    ) -> Transacao:
        if dados.conta_origem_id == dados.conta_destino_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Conta de origem e destino devem ser diferentes",
            )

        conta_origem = await self.servico_conta.obter_conta_do_usuario(
            sessao,
            dados.conta_origem_id,
            usuario,
        )
        conta_destino = await self.repositorio_conta.obter_por_id(sessao, dados.conta_destino_id)
        if not conta_destino:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conta de destino nao encontrada",
            )

        valor = self._normalizar_valor(dados.valor)
        if conta_origem.saldo < valor:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Saldo insuficiente",
            )

        conta_origem.saldo -= valor
        conta_destino.saldo += valor
        await self.repositorio_conta.atualizar(sessao, conta_origem)
        await self.repositorio_conta.atualizar(sessao, conta_destino)

        transacao = Transacao(
            conta_id=conta_origem.id,
            conta_destino_id=conta_destino.id,
            tipo_transacao=TipoTransacao.TRANSFERENCIA,
            valor=valor,
            descricao=dados.descricao,
        )
        await self.repositorio_transacao.criar(sessao, transacao)
        await sessao.commit()
        return transacao

    async def exibir_extrato(
        self,
        sessao: AsyncSession,
        usuario: Usuario,
        id_conta: str,
    ) -> list[Transacao]:
        await self.servico_conta.obter_conta_do_usuario(sessao, id_conta, usuario)
        return await self.repositorio_transacao.listar_por_conta_id(sessao, id_conta)

    @staticmethod
    def _normalizar_valor(valor: Decimal) -> Decimal:
        if valor <= Decimal("0"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O valor deve ser maior que zero",
            )
        return valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
