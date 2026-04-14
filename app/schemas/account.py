from datetime import datetime
from decimal import Decimal

from pydantic import AliasChoices, BaseModel, ConfigDict, Field


class ContaCriacao(BaseModel):
    moeda: str = Field(
        default="BRL",
        min_length=3,
        max_length=3,
        description="Codigo da moeda da conta (ex.: BRL).",
        examples=["BRL"],
        validation_alias=AliasChoices("moeda", "currency"),
    )


class ContaResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str = Field(description="Identificador da conta corrente.")
    usuario_id: str = Field(description="Identificador do dono da conta.")
    saldo: Decimal = Field(description="Saldo atual da conta.")
    moeda: str = Field(description="Moeda da conta.")
    criado_em: datetime = Field(description="Data de criacao da conta.")
