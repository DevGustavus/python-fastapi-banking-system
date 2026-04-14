from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.account import Conta


class RepositorioConta:
    async def obter_por_id(self, sessao: AsyncSession, id_conta: str) -> Conta | None:
        consulta = select(Conta).where(Conta.id == id_conta)
        resultado = await sessao.execute(consulta)
        return resultado.scalar_one_or_none()

    async def listar_por_usuario_id(self, sessao: AsyncSession, id_usuario: str) -> list[Conta]:
        consulta = select(Conta).where(Conta.usuario_id == id_usuario)
        resultado = await sessao.execute(consulta)
        return list(resultado.scalars().all())

    async def criar(self, sessao: AsyncSession, conta: Conta) -> Conta:
        sessao.add(conta)
        await sessao.flush()
        await sessao.refresh(conta)
        return conta

    async def atualizar(self, sessao: AsyncSession, conta: Conta) -> None:
        await sessao.flush()
        await sessao.refresh(conta)
