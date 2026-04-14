from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import TYPE_CHECKING
from uuid import uuid4

from sqlalchemy import DateTime, Enum as SqlEnum, ForeignKey, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.account import Conta


class TipoTransacao(str, Enum):
    DEPOSITO = "deposito"
    SAQUE = "saque"
    TRANSFERENCIA = "transferencia"


class Transacao(Base):
    __tablename__ = "transactions"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )
    conta_id: Mapped[str] = mapped_column(
        "account_id",
        String(36),
        ForeignKey("accounts.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    conta_destino_id: Mapped[str | None] = mapped_column(
        "to_account_id",
        String(36),
        ForeignKey("accounts.id", ondelete="SET NULL"),
        index=True,
    )
    tipo_transacao: Mapped[TipoTransacao] = mapped_column(
        "transaction_type",
        SqlEnum(TipoTransacao),
        nullable=False,
    )
    valor: Mapped[Decimal] = mapped_column("amount", Numeric(14, 2), nullable=False)
    descricao: Mapped[str | None] = mapped_column("description", Text)
    criado_em: Mapped[datetime] = mapped_column(
        "created_at",
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    conta_origem: Mapped["Conta"] = relationship(
        back_populates="transacoes_saida",
        foreign_keys=[conta_id],
    )
    conta_destino: Mapped["Conta | None"] = relationship(
        back_populates="transacoes_entrada",
        foreign_keys=[conta_destino_id],
    )
