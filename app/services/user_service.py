from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import gerar_hash_senha, verificar_senha
from app.models.user import Usuario
from app.repositories.user_repository import RepositorioUsuario
from app.schemas.user import UsuarioCriacao


class ServicoUsuario:
    def __init__(self, repositorio_usuario: RepositorioUsuario | None = None) -> None:
        self.repositorio_usuario = repositorio_usuario or RepositorioUsuario()

    async def cadastrar_usuario(self, sessao: AsyncSession, dados_usuario: UsuarioCriacao) -> Usuario:
        usuario_existente = await self.repositorio_usuario.obter_por_email(
            sessao,
            dados_usuario.email,
        )
        if usuario_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email ja cadastrado",
            )

        usuario = Usuario(
            nome_completo=dados_usuario.nome_completo,
            email=dados_usuario.email,
            hash_senha=gerar_hash_senha(dados_usuario.senha),
        )
        await self.repositorio_usuario.criar(sessao, usuario)
        await sessao.commit()
        return usuario

    async def autenticar_usuario(
        self,
        sessao: AsyncSession,
        email: str,
        senha: str,
    ) -> Usuario | None:
        usuario = await self.repositorio_usuario.obter_por_email(sessao, email)
        if not usuario:
            return None
        if not verificar_senha(senha, usuario.hash_senha):
            return None
        return usuario

    async def obter_usuario_por_id(self, sessao: AsyncSession, id_usuario: str) -> Usuario | None:
        return await self.repositorio_usuario.obter_por_id(sessao, id_usuario)
