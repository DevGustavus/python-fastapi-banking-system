from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import obter_configuracoes
from app.models.base import Base

configuracoes = obter_configuracoes()

engine = create_async_engine(
    configuracoes.uri_banco_sqlalchemy,
    echo=configuracoes.environment == "development",
    future=True,
)

SessaoAssincronaLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession,
)


async def obter_sessao_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessaoAssincronaLocal() as sessao:
        yield sessao


async def inicializar_banco() -> None:
    import app.models.account  # noqa: F401
    import app.models.transaction  # noqa: F401
    import app.models.user  # noqa: F401

    async with engine.begin() as conexao:
        await conexao.run_sync(Base.metadata.create_all)
