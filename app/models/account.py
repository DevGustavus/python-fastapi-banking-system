from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.transaction import Transacao
    from app.models.user import Usuario


class Conta(Base):
    __tablename__ = "accounts"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )
    usuario_id: Mapped[str] = mapped_column(
        "user_id",
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    saldo: Mapped[Decimal] = mapped_column(
        "balance",
        Numeric(14, 2),
        default=Decimal("0.00"),
        nullable=False,
    )
    moeda: Mapped[str] = mapped_column("currency", String(3), default="BRL", nullable=False)
    criado_em: Mapped[datetime] = mapped_column(
        "created_at",
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    atualizado_em: Mapped[datetime] = mapped_column(
        "updated_at",
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    titular: Mapped["Usuario"] = relationship(back_populates="contas")
    transacoes_saida: Mapped[list["Transacao"]] = relationship(
        back_populates="conta_origem",
        foreign_keys="Transacao.conta_id",
        cascade="all, delete-orphan",
    )
    transacoes_entrada: Mapped[list["Transacao"]] = relationship(
        back_populates="conta_destino",
        foreign_keys="Transacao.conta_destino_id",
    )
