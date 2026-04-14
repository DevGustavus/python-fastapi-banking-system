from datetime import datetime
from typing import TYPE_CHECKING
from uuid import uuid4

from sqlalchemy import Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.account import Conta


class Usuario(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )
    nome_completo: Mapped[str] = mapped_column("full_name", String(120), nullable=False)
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
    )
    hash_senha: Mapped[str] = mapped_column("password_hash", String(255), nullable=False)
    ativo: Mapped[bool] = mapped_column("is_active", Boolean, default=True, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(
        "created_at",
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    contas: Mapped[list["Conta"]] = relationship(
        back_populates="titular",
        cascade="all, delete-orphan",
    )
