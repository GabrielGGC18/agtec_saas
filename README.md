# Agtec-saas — Sistema SaaS da Prefeitura de Palmas

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.2-green)
![DRF](https://img.shields.io/badge/DRF-latest-red)

Sistema SaaS modular desenvolvido sobre o AgtecCore para a Prefeitura de Palmas. Organizado como monolito modular por apps Django, expoe API REST via Django REST Framework.

---

## Requisitos

- Python 3.12
- [uv](https://docs.astral.sh/uv/) (gerenciador de dependencias)
- Git

---

## Setup local

### 1. Clone o repositorio

```shell
git clone <url-do-repositorio>
cd agtec_saas
```

### 2. Instale as dependencias

```shell
uv sync
```

### 3. Configure o arquivo de ambiente

```shell
cp .env.example .env
```

Edite `.env` com as credenciais do banco de dados e demais configuracoes.

### 4. Ative o ambiente virtual

```shell
source .venv/bin/activate
```

### 5. Execute as migracoes

```shell
python manage.py migrate
```

### 6. Crie o superusuario inicial

```shell
python mock_superuser.py
```

### 7. Inicie o servidor

```shell
python manage.py runserver
```

Acesse em `http://localhost:8000`.

---

## Comandos de desenvolvimento

```shell
# Aplicar migracoes
python manage.py migrate

# Criar migracoes apos alteracoes em models
python manage.py makemigrations

# Executar suite de testes
pytest

# Gerar nova SECRET_KEY (com .venv ativa)
python contrib/secret_gen.py
```

---

## Documentacao

| Documento | Descricao |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | Visao geral da arquitetura do sistema |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Guia de contribuicao, fluxo de branches e convencao de commits |
| [AGENTS.md](AGENTS.md) | Regras de atuacao de agentes de IA no projeto |
| [.ia/README.md](.ia/README.md) | Governanca de IA: skills, tasks e documentacao arquitetural |

---

## Licenca

[MIT](LICENSE)
