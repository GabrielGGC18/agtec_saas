# Arquitetura — Agtec-saas

## Visão Geral

Sistema SaaS da Prefeitura de Palmas gerado a partir do [AgtecCore](https://git.palmas.to.gov.br/dti-desenvolvimento/agteccore). Stack Django monolítica com DRF para API REST e templates Django para UI web.

---

## Stack

| Camada | Tecnologia | Versão |
|---|---|---|
| Linguagem | Python | 3.12 |
| Framework web | Django | 5.2.x |
| API REST | Django REST Framework | 3.16.x |
| Auth REST | dj-rest-auth + SimpleJWT | — |
| Docs API | drf-spectacular (Swagger/ReDoc) | — |
| DB produção | PostgreSQL | — |
| DB local/dev | SQLite | — |
| Dep. manager | uv | — |
| Servidor prod | Gunicorn | — |
| Monitoramento | Elastic APM + Sentry | — |
| Frontend | Django Templates + static files | — |

---

## Estrutura de Diretórios

```
agtec_saas/
├── base/                   # Configuração central
│   ├── settings.py         # Settings único (dev/prod via .env)
│   ├── urls.py             # URL raiz
│   ├── wsgi.py
│   └── asgi.py
│
├── core/                   # Base reutilizável (não modificar diretamente)
│   ├── models.py           # BaseModel com audit fields
│   ├── middleware/         # Middlewares customizados
│   ├── views/              # Views base genéricas
│   ├── templatetags/       # Tags Django customizadas
│   ├── validators/         # Validadores reutilizáveis
│   ├── management/         # Commands Django
│   └── static/             # Assets estáticos base
│
├── usuario/                # App de usuário customizado
│   ├── models.py           # CustomUser extende AbstractUser
│   ├── views/              # Views de auth/perfil
│   ├── middleware/         # Middleware de sessão/auth
│   └── templates/          # Templates de login/perfil
│
├── configuracao_core/      # Configurações do sistema em runtime
│   ├── models.py           # Parâmetros configuráveis
│   └── forms/              # Formulários de configuração
│
├── atendimento/            # App de atendimento (desativado por padrão)
│   └── templates/
│
├── contrib/                # Módulos contribuídos/externos
├── docs/                   # Documentação técnica (MkDocs)
├── .ia/                    # Governança de IA
│   ├── skills/             # Skills por domínio
│   └── docs/               # Specs, tasks, guias
│
├── manage.py
├── mock_superuser.py       # Script de criação de superuser dev
├── pyproject.toml
├── .env                    # Configuração de ambiente (não versionar)
└── db.sqlite3              # Banco local (não versionar)
```

---

## Apps Django

### `core`
Base do framework. Contém `BaseModel` (UUID pk, created_at, updated_at, deleted, audit), views genéricas CRUD, templatetags, validators e management commands. **Não criar lógica de negócio aqui.**

### `usuario`
Modelo `CustomUser` extende `AbstractUser`. Gerencia autenticação, perfil e permissões. Middleware de log de acesso incluído.

### `configuracao_core`
Parâmetros de sistema configuráveis em runtime (sem deploy). Ex.: horários de atendimento, dias da semana, senha padrão.

### `atendimento`
App de atendimento ao cidadão. Desativado em `INSTALLED_APPS` — ativar quando necessário.

---

## API REST

- Base URL: `/api/`
- Auth: JWT via `dj-rest-auth` + `djangorestframework-simplejwt`
- Docs: `/api/schema/swagger-ui/` e `/api/schema/redoc/`
- Serializers: drf-spectacular para geração automática de schema OpenAPI

---

## Fluxo de Autenticação

```
Cliente → POST /api/auth/login/ → JWT (access + refresh)
         → Authorization: Bearer <access_token>
         → POST /api/auth/token/refresh/ (renovar)
```

---

## Configuração de Ambiente

Toda config via `.env` lida por `python-decouple`. Variáveis críticas:

| Var | Descrição |
|---|---|
| `SECRET_KEY` | Django secret key |
| `DEBUG` | True em dev |
| `DB_ENGINE` | Backend de banco |
| `DB_NAME` | Nome do banco / path SQLite |
| `ENVIRONMENT` | `desenvolvimento` / `producao` |
| `SENTRY_DNS` | DSN do Sentry (prod) |
| `ELASTIC_APM_SERVER_URL` | APM endpoint |

---

## Decisões de Design

- **Gerado via AgtecCore**: estrutura padronizada da DTI Palmas. Atualizações upstream podem ser incorporadas via merge.
- **Settings único**: sem split dev/prod. Comportamento controlado por `DEBUG` e `ENVIRONMENT` no `.env`.
- **UUID como PK**: todos os models via `BaseModel` usam UUID v4.
- **Soft delete**: `BaseModel` tem campo `deleted` — nunca deletar registro fisicamente.
