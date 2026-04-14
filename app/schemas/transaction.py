from datetime import datetime
from decimal import Decimal

from pydantic import AliasChoices, BaseModel, ConfigDict, Field

from app.models.transaction import TipoTransacao


class TransacaoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str = Field(description="Identificador da transacao.")
    conta_id: str = Field(description="Conta de origem da transacao.")
    conta_destino_id: str | None = Field(
        default=None,
        description="Conta de destino, quando aplicavel.",
    )
    tipo_transacao: TipoTransacao = Field(description="Tipo da transacao.")
    valor: Decimal = Field(description="Valor da transacao.")
    descricao: str | None = Field(default=None, description="Descricao da transacao.")
    criado_em: datetime = Field(description="Data e hora da transacao.")


class RequisicaoDeposito(BaseModel):
    conta_id: str = Field(
        description="Identificador da conta para deposito.",
        validation_alias=AliasChoices("conta_id", "account_id"),
    )
    valor: Decimal = Field(
        gt=0,
        description="Valor do deposito. Deve ser maior que zero.",
        validation_alias=AliasChoices("valor", "amount"),
    )
    descricao: str | None = Field(
        default=None,
        max_length=255,
        description="Descricao opcional do deposito.",
        validation_alias=AliasChoices("descricao", "description"),
    )


class RequisicaoSaque(BaseModel):
    conta_id: str = Field(
        description="Identificador da conta para saque.",
        validation_alias=AliasChoices("conta_id", "account_id"),
    )
    valor: Decimal = Field(
        gt=0,
        description="Valor do saque. Deve ser maior que zero.",
        validation_alias=AliasChoices("valor", "amount"),
    )
    descricao: str | None = Field(
        default=None,
        max_length=255,
        description="Descricao opcional do saque.",
        validation_alias=AliasChoices("descricao", "description"),
    )


class RequisicaoTransferencia(BaseModel):
    conta_origem_id: str = Field(
        description="Conta de origem da transferencia.",
        validation_alias=AliasChoices("conta_origem_id", "from_account_id"),
    )
    conta_destino_id: str = Field(
        description="Conta de destino da transferencia.",
        validation_alias=AliasChoices("conta_destino_id", "to_account_id"),
    )
    valor: Decimal = Field(
        gt=0,
        description="Valor da transferencia. Deve ser maior que zero.",
        validation_alias=AliasChoices("valor", "amount"),
    )
    descricao: str | None = Field(
        default=None,
        max_length=255,
        description="Descricao opcional da transferencia.",
        validation_alias=AliasChoices("descricao", "description"),
    )
