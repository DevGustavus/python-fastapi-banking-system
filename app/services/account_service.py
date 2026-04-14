from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.account import Conta
from app.models.user import Usuario
from app.repositories.account_repository import RepositorioConta


class ServicoConta:
    def __init__(self, repositorio_conta: RepositorioConta | None = None) -> None:
        self.repositorio_conta = repositorio_conta or RepositorioConta()

    async def criar_conta(
        self,
        sessao: AsyncSession,
        usuario: Usuario,
        moeda: str = "BRL",
    ) -> Conta:
        conta = Conta(
            usuario_id=usuario.id,
            moeda=moeda.upper(),
        )
        await self.repositorio_conta.criar(sessao, conta)
        await sessao.commit()
        return conta

    async def listar_contas_usuario(self, sessao: AsyncSession, usuario: Usuario) -> list[Conta]:
        return await self.repositorio_conta.listar_por_usuario_id(sessao, usuario.id)

    async def obter_conta_do_usuario(
        self,
        sessao: AsyncSession,
        id_conta: str,
        usuario: Usuario,
    ) -> Conta:
        conta = await self.repositorio_conta.obter_por_id(sessao, id_conta)
        if not conta:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conta nao encontrada",
            )
        if conta.usuario_id != usuario.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Voce nao tem acesso a esta conta",
            )
        return conta
