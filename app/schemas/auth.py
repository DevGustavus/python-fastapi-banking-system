from pydantic import BaseModel, Field


class TokenAcesso(BaseModel):
    access_token: str = Field(description="Token JWT para autenticacao.")
    token_type: str = Field(default="bearer", description="Tipo do token retornado.")
