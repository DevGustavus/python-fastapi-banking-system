from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1 import accounts as rotas_contas
from app.api.v1 import auth as rotas_autenticacao
from app.api.v1 import transactions as rotas_transacoes
from app.api.v1 import users as rotas_usuarios
from app.core.config import obter_configuracoes
from app.db.session import inicializar_banco

configuracoes = obter_configuracoes()

metadados_tags = [
    {"name": "Autenticacao", "description": "Operacoes de login e cadastro com JWT."},
    {"name": "Usuarios", "description": "Dados do usuario autenticado."},
    {"name": "Contas", "description": "Cadastro e consulta de contas correntes."},
    {"name": "Transacoes", "description": "Depositos, saques, transferencias e extrato."},
    {"name": "Saude", "description": "Status de disponibilidade da API."},
]


@asynccontextmanager
async def lifespan(_: FastAPI):
    await inicializar_banco()
    yield


app = FastAPI(
    title=configuracoes.app_name,
    version=configuracoes.app_version,
    description=(
        "API bancaria assincrona para gerenciamento de contas correntes, "
        "transacoes e autenticacao JWT."
    ),
    lifespan=lifespan,
    openapi_tags=metadados_tags,
)


@app.get(
    "/saude",
    tags=["Saude"],
    summary="Verificar saude da API",
    description="Retorna o status da aplicacao para monitoramento.",
)
async def verificar_saude() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(rotas_autenticacao.roteador, prefix=configuracoes.api_v1_prefix)
app.include_router(rotas_usuarios.roteador, prefix=configuracoes.api_v1_prefix)
app.include_router(rotas_contas.roteador, prefix=configuracoes.api_v1_prefix)
app.include_router(rotas_transacoes.roteador, prefix=configuracoes.api_v1_prefix)
