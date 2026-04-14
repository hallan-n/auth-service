# Auth Service

API de autenticação e gerenciamento de aplicações, papéis e usuários de aplicação.

## Visão Geral

Este projeto é uma API construída com FastAPI, SQLAlchemy e JWT para:
- criação e autenticação de usuários
- criação e gerenciamento de aplicações
- definição de roles por aplicação
- cadastro e autenticação de usuários de aplicação (app users)

## Estrutura Principal

- `app/main.py` - inicializa o FastAPI e registra rotas
- `app/database.py` - configuração do SQLAlchemy
- `app/security.py` - hashing de senha e criação/validação de JWT
- `app/models.py` - modelos de dados para `User`, `Application`, `Role` e `AppUser`
- `app/routes/` - rotas REST
- `app/schemas/` - validação de payloads com Pydantic

## Requisitos

- Python 3.12+
- Dependências listadas em `pyproject.toml`

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install .
```

## Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
ENVIROMENT=development
DEV_DATABASE_URL=sqlite:///./dev.db
PROD_DATABASE_URL=postgresql://user:pass@host:port/dbname
SECRET_KEY=uma_chave_secreta_segura
ALGORITHM=HS256
EXPIRE=30
```

- `ENVIROMENT`: define se usa `DEV_DATABASE_URL` ou `PROD_DATABASE_URL`
- `SECRET_KEY`: chave usada para assinar os tokens JWT
- `ALGORITHM`: algoritmo JWT (por ex. `HS256`)
- `EXPIRE`: tempo de expiração do token em minutos

## Executando a Aplicação

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`.

## Banco de Dados

No `app/main.py`, as tabelas são criadas automaticamente na inicialização do servidor com:

```python
Base.metadata.create_all(bind=engine)
```

Também há suporte a migrações via Alembic. Para aplicar migrações:

```bash
alembic upgrade head
```

## Endpoints Principais

### Usuário padrão
- `POST /user`
  - Cria um novo usuário
  - Body: `{ "email": "user@example.com", "password": "secret" }`
- `GET /user/me`
  - Retorna dados do usuário autenticado
  - Header: `token: <JWT>`

### Login
- `POST /auth`
  - Faz login do usuário padrão e retorna JWT
  - Body: `{ "email": "user@example.com", "password": "secret" }`

### Aplicações
> Nota: a rota atual registrada é `/applicantion` conforme o código.
- `GET /applicantion`
  - Lista aplicações do usuário autenticado
  - Header: `token: <JWT>`
- `GET /applicantion?public_id=<uuid>`
  - Busca aplicação específica do usuário autenticado
- `POST /applicantion`
  - Cria nova aplicação
  - Body: `{ "name": "Minha App" }`
- `PUT /applicantion`
  - Atualiza aplicação existente
  - Body: `{ "public_id": "<uuid>", "name": "Novo Nome" }`
- `DELETE /applicantion?public_id=<uuid>`
  - Remove aplicação do usuário autenticado

### Roles
- `GET /role/{application_public_id}`
  - Lista roles da aplicação
- `GET /role/{application_public_id}?id=<int>`
  - Retorna role específica
- `POST /role/{application_public_id}`
  - Cria nova role
  - Body: `{ "name": "admin" }`
- `PUT /role/{application_public_id}`
  - Atualiza uma role
  - Body: `{ "id": 1, "name": "admin" }`
- `DELETE /role/{application_public_id}?id=<int>`
  - Remove role

### Usuários de aplicação
- `GET /app_user/{application_public_id}`
  - Lista usuários da aplicação
- `GET /app_user/{application_public_id}?id=<int>`
  - Retorna usuário de aplicação específico
- `POST /app_user/{application_public_id}`
  - Cria usuário de aplicação
  - Body: `{ "email": "apiuser@example.com", "password": "secret" }`
- `PUT /app_user/{application_public_id}`
  - Atualiza usuário de aplicação
  - Body: `{ "id": 1, "email": "apiuser@example.com", "password": "secret", "role_id": 2 }`
- `DELETE /app_user/{application_public_id}?id=<int>`
  - Remove usuário da aplicação
- `POST /app_user/{application_public_id}/auth`
  - Autentica usuário de aplicação e retorna JWT
  - Body: `{ "email": "apiuser@example.com", "password": "secret" }`

## Autenticação

A maioria dos endpoints exige JWT no header `token`.

Exemplo:

```http
token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## Observações

- As senhas são armazenadas com bcrypt.
- O JWT é criado em `app/security.py` com expiração definida pela variável `EXPIRE`.
- Para gerenciar aplicações e roles, o usuário autenticado deve ser o dono da aplicação.

## Desenvolvimento

- Código principal em `app/routes`
- Schemas em `app/schemas`
- Modelos em `app/models.py`
- Segurança e JWT em `app/security.py`

## Licença

Projeto sem licença definida.
