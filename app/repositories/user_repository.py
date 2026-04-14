from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import Usuario


class RepositorioUsuario:
    async def obter_por_id(self, sessao: AsyncSession, id_usuario: str) -> Usuario | None:
        consulta = select(Usuario).where(Usuario.id == id_usuario)
        resultado = await sessao.execute(consulta)
        return resultado.scalar_one_or_none()

    async def obter_por_email(self, sessao: AsyncSession, email: str) -> Usuario | None:
        consulta = select(Usuario).where(Usuario.email == email)
        resultado = await sessao.execute(consulta)
        return resultado.scalar_one_or_none()

    async def criar(self, sessao: AsyncSession, usuario: Usuario) -> Usuario:
        sessao.add(usuario)
        await sessao.flush()
        await sessao.refresh(usuario)
        return usuario
