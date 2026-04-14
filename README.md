# API Bancaria Assincrona com FastAPI

Projeto alinhado ao desafio da DIO para construir uma API REST assincrona com:

- FastAPI + SQLAlchemy Async
- Autenticacao JWT
- Operacoes bancarias (deposito, saque, transferencia e extrato)
- SQLite no desenvolvimento
- PostgreSQL no Render em producao

## Estrutura

app/
|- main.py
|- api/
| |- deps.py
| |- v1/
| |- auth.py
| |- users.py
| |- accounts.py
| |- transactions.py
|- core/
| |- config.py
| |- security.py
|- models/
| |- user.py
| |- account.py
| |- transaction.py
|- schemas/
| |- user.py
| |- account.py
| |- transaction.py
| |- auth.py
|- services/
| |- user_service.py
| |- account_service.py
| |- transaction_service.py
|- repositories/
| |- user_repository.py
| |- account_repository.py
| |- transaction_repository.py
|- db/
| |- session.py

tests/
|- unit/
|- integration/
|- conftest.py

## Como rodar local

1. Criar ambiente virtual:

```bash
python -m venv .venv
```

2. Ativar no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

4. Criar arquivo `.env`:

```powershell
copy .env.example .env
```

5. Iniciar a API:

```bash
uvicorn app.main:app --reload
```

6. Abrir documentacao OpenAPI:

- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Saude: http://127.0.0.1:8000/saude

## Endpoints principais (pt-BR)

Autenticacao:

- POST `/api/v1/autenticacao/cadastrar`
- POST `/api/v1/autenticacao/login`

Usuarios:

- GET `/api/v1/usuarios/perfil`

Contas:

- POST `/api/v1/contas/`
- GET `/api/v1/contas/minhas`

Transacoes:

- POST `/api/v1/transacoes/deposito`
- POST `/api/v1/transacoes/saque`
- POST `/api/v1/transacoes/transferencia`
- GET `/api/v1/transacoes/contas/{id_conta}/extrato`

## Campos de payload em pt-BR

Cadastro de usuario (`POST /api/v1/autenticacao/cadastrar`):

```json
{
  "nome_completo": "Maria da Silva",
  "email": "maria@email.com",
  "senha": "SenhaSegura123"
}
```

Criar conta (`POST /api/v1/contas/`):

```json
{
  "moeda": "BRL"
}
```

Depositar (`POST /api/v1/transacoes/deposito`):

```json
{
  "conta_id": "id-da-conta",
  "valor": 100.0,
  "descricao": "Deposito inicial"
}
```

Sacar (`POST /api/v1/transacoes/saque`):

```json
{
  "conta_id": "id-da-conta",
  "valor": 50.0,
  "descricao": "Saque no caixa"
}
```

Transferir (`POST /api/v1/transacoes/transferencia`):

```json
{
  "conta_origem_id": "id-origem",
  "conta_destino_id": "id-destino",
  "valor": 25.0,
  "descricao": "Transferencia entre contas"
}
```

## Banco por ambiente

Desenvolvimento (SQLite):

```env
DATABASE_URL=
SQLITE_DB_PATH=./banking.db
```

Producao no Render (PostgreSQL):

- Defina `DATABASE_URL` no painel do Render.
- Conversao automatica para driver async:
  - `postgres://...` -> `postgresql+asyncpg://...`
  - `postgresql://...` -> `postgresql+asyncpg://...`
- Configure tambem:
  - `SECRET_KEY` com valor forte
  - `ENVIRONMENT=production`

## Regras implementadas no desafio

- Nao permite deposito com valor menor ou igual a zero.
- Nao permite saque com valor menor ou igual a zero.
- Valida saldo antes do saque e transferencia.
- Extrato retorna transacoes da conta.
- Endpoints protegidos com JWT.

## Testes

```bash
pytest -q
```
