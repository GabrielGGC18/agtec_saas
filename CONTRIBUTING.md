# Contribuindo com o Agtec-saas

## Requisitos

- Python 3.12
- [uv](https://docs.astral.sh/uv/) (gerenciador de dependências)
- Git

---

## Setup local

### 1. Clone o repositório

```shell
git clone <url-do-repositorio>
cd agtec_saas
```

### 2. Instale as dependências

```shell
uv sync
```

### 3. Configure o arquivo de ambiente

Copie o arquivo de exemplo e ajuste as variáveis conforme seu ambiente local:

```shell
cp .env.example .env
```

Edite `.env` com as credenciais do banco de dados e demais configurações necessárias.

### 4. Ative o ambiente virtual

```shell
source .venv/bin/activate
```

### 5. Execute as migrações

```shell
python manage.py migrate
```

### 6. Crie o superusuario inicial

```shell
python mock_superuser.py
```

### 7. Inicie o servidor de desenvolvimento

```shell
python manage.py runserver
```

O servidor estará disponivel em `http://localhost:8000`.

---

## Fluxo de branches

| Branch | Finalidade |
|---|---|
| `main` | Producao — recebe apenas merges revisados de `desenvolvimento` |
| `desenvolvimento` | Base de integracao — toda feature parte daqui |
| `task-DD-MM-YYYY-<hash10>` | Branch de feature/task individual |

Passos:

1. Checkout a partir de `desenvolvimento`:
   ```shell
   git checkout desenvolvimento
   git checkout -b task-DD-MM-YYYY-<hash10>
   ```
2. Implemente a task.
3. Abra pull request apontando para `desenvolvimento`.
4. Apos revisao e aprovacao, merge em `desenvolvimento`.
5. Merges para `main` ocorrem em releases planejadas.

---

## Convencao de commits

Este projeto adota [Conventional Commits](https://www.conventionalcommits.org/).

Formatos aceitos:

```
feat: adiciona endpoint de listagem de atendimentos
fix: corrige validacao de CPF no serializer de usuario
docs: atualiza instrucoes de setup no README
refactor: extrai logica de paginacao para mixin reutilizavel
test: adiciona testes para o fluxo de autenticacao JWT
```

Regras:
- Use o imperativo no presente em portugues.
- Limite a linha de assunto a 72 caracteres.
- Nao inclua credenciais, tokens ou senhas em nenhum commit.

---

## Fluxo de tasks com IA (`.ia/`)

Toda demanda de desenvolvimento — feature, bugfix, refactor, documentacao — deve seguir o fluxo abaixo antes de qualquer implementacao:

1. Crie um arquivo de task em `.ia/docs/tasks/todo/` usando o template em `.ia/docs/templates/task-template.md`.
2. Nomeie o arquivo como `task-DD-MM-YYYY-<hash10>.md`.
3. Aguarde aprovacao humana explicita antes de iniciar a implementacao.
4. Apos a conclusao, mova o arquivo para `.ia/docs/tasks/done/`.

Consulte `AGENTS.md` (raiz do projeto) para as regras completas de atuacao de agentes de IA.

---

## Skills disponiveis

O diretorio `.ia/skills/` contem skills internas de IA organizadas por camada (models, serializers, views, testes, migrações, etc.).

Consulte `.ia/README.md` para a lista completa e descricao de cada skill.

---

## Prohibicoes

- Agentes de IA **nao devem** executar `git commit`, `git push`, `git rebase` ou `git pull` diretamente sem instrucao explicita do responsavel humano.
- Alteracoes em `core/` exigem autorizacao explicita do responsavel tecnico do projeto.
- Nao inclua segredos (senhas, tokens, chaves de API) em codigo-fonte ou commits.
