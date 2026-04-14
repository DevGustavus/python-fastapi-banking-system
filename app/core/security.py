from datetime import datetime, timedelta, timezone
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import obter_configuracoes

ALGORITHM = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verificar_senha(senha_texto_plano: str, senha_hash: str) -> bool:
    return pwd_context.verify(senha_texto_plano, senha_hash)


def gerar_hash_senha(senha: str) -> str:
    return pwd_context.hash(senha)


def criar_token_acesso(assunto: str, minutos_expiracao: int | None = None) -> str:
    configuracoes = obter_configuracoes()
    intervalo_expiracao = timedelta(
        minutes=(
            minutos_expiracao
            if minutos_expiracao is not None
            else configuracoes.access_token_expire_minutes
        )
    )
    expira_em = datetime.now(timezone.utc) + intervalo_expiracao
    dados_token: dict[str, Any] = {"sub": assunto, "exp": expira_em}
    return jwt.encode(dados_token, configuracoes.secret_key, algorithm=ALGORITHM)


def decodificar_token_acesso(token: str) -> dict[str, Any] | None:
    configuracoes = obter_configuracoes()
    try:
        return jwt.decode(token, configuracoes.secret_key, algorithms=[ALGORITHM])
    except JWTError:
        return None
