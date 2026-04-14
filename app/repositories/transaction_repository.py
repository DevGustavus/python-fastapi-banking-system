from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.transaction import Transacao


class RepositorioTransacao:
    async def criar(self, sessao: AsyncSession, transacao: Transacao) -> Transacao:
        sessao.add(transacao)
        await sessao.flush()
        await sessao.refresh(transacao)
        return transacao

    async def listar_por_conta_id(
        self,
        sessao: AsyncSession,
        id_conta: str,
    ) -> list[Transacao]:
        consulta = (
            select(Transacao)
            .where(
                or_(
                    Transacao.conta_id == id_conta,
                    Transacao.conta_destino_id == id_conta,
                )
            )
            .order_by(Transacao.criado_em.desc())
        )
        resultado = await sessao.execute(consulta)
        return list(resultado.scalars().all())
