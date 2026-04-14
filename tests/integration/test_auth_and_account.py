from uuid import uuid4

import pytest


@pytest.mark.asyncio
async def test_fluxo_cadastro_login_e_criacao_conta(client):
    email = f"user-{uuid4().hex}@example.com"
    senha = "SecurePass123"

    payload_cadastro = {
        "nome_completo": "Test User",
        "email": email,
        "senha": senha,
    }
    resposta_cadastro = await client.post(
        "/api/v1/autenticacao/cadastrar",
        json=payload_cadastro,
    )
    assert resposta_cadastro.status_code == 201

    resposta_login = await client.post(
        "/api/v1/autenticacao/login",
        data={"username": email, "password": senha},
    )
    assert resposta_login.status_code == 200

    token = resposta_login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    resposta_criar_conta = await client.post(
        "/api/v1/contas/",
        json={"moeda": "BRL"},
        headers=headers,
    )
    assert resposta_criar_conta.status_code == 201

    resposta_listar_contas = await client.get("/api/v1/contas/minhas", headers=headers)
    assert resposta_listar_contas.status_code == 200
    assert len(resposta_listar_contas.json()) >= 1
