import pytest


@pytest.mark.asyncio
async def test_endpoint_saude(client):
    resposta = await client.get("/saude")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok"}
