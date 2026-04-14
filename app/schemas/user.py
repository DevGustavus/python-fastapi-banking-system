from datetime import datetime

from pydantic import AliasChoices, BaseModel, ConfigDict, EmailStr, Field


class UsuarioCriacao(BaseModel):
    nome_completo: str = Field(
        min_length=3,
        max_length=120,
        description="Nome completo do usuario.",
        examples=["Maria da Silva"],
        validation_alias=AliasChoices("nome_completo", "full_name"),
    )
    email: EmailStr = Field(description="Email unico para autenticacao.")
    senha: str = Field(
        min_length=8,
        max_length=128,
        description="Senha com no minimo 8 caracteres.",
        examples=["SenhaSegura123"],
        validation_alias=AliasChoices("senha", "password"),
    )


class UsuarioResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str = Field(description="Identificador unico do usuario.")
    nome_completo: str = Field(description="Nome completo do usuario.")
    email: EmailStr = Field(description="Email do usuario.")
    ativo: bool = Field(description="Indica se o usuario esta ativo.")
    criado_em: datetime = Field(description="Data de criacao do usuario.")
