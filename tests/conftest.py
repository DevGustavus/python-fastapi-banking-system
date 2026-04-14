import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from app.db.session import inicializar_banco
from app.main import app


@pytest_asyncio.fixture
async def client() -> AsyncClient:
    await inicializar_banco()
    transporte = ASGITransport(app=app)
    async with AsyncClient(transport=transporte, base_url="http://test") as cliente_assincrono:
        yield cliente_assincrono
