# Resumo da Sessão — 2026-06-02

## O que foi feito

### 1. Clone do AgtecCore
- Repositório: `git@git.palmas.to.gov.br:dti-desenvolvimento/agteccore.git`
- Clonado em `/home/gabriel/agteccore`

### 2. Setup do ambiente
- `uv sync` executado dentro de `/home/gabriel/agteccore` — dependências instaladas com sucesso

### 3. Geração do projeto Agtec-saas
- Script usado: `generate_project.py` (Opção 1 do README — recomendado)
- Comando final:
```bash
echo "S" | python generate_project.py \
  --project-name "Agtec-saas" \
  --client-name "Prefeitura de Palmas" \
  --description "Sistema SaaS baseado no AgtecCore" \
  --author-name "GabrielGGC18" \
  --domain-name "palmas.to.gov.br" \
  --email "bexcbr@gmail.com" \
  --flutter-org "Agtec" \
  --docker-port 8080 \
  --postgre-port 5432 \
  --no-build-apps
```
- Projeto gerado em: `/home/gabriel/agtec_saas`
- 1184 arquivos copiados
- `.env` criado com SECRET_KEY gerada
- `uv sync` executado automaticamente
- `git init` + branch `desenvolvimento` criada
- `git commit` inicial falhou (hook bloqueou) — sem impacto

### 4. Próximos passos planejados (não executados — sessão encerrada antes)
- [ ] Configurar `.env` para usar **SQLite** (local dev)
- [ ] Criar `ARCHITECTURE.md` — documentação de arquitetura completa
- [ ] Criar `TASKS.md` — backlog de tarefas para o projeto
- [ ] Rodar `python manage.py migrate`
- [ ] Rodar `python mock_superuser.py`
- [ ] Criar landing page 3D inspirada no Sketchfab (Three.js)

## Estrutura do projeto gerado

```
/home/gabriel/agtec_saas/
├── base/           # settings, urls, wsgi, asgi
├── core/           # middleware, utils, models base, templatetags
├── usuario/        # app de usuário customizado
├── configuracao_core/  # configurações do sistema
├── atendimento/    # app de atendimento
├── .ia/            # governança de IA (skills, docs, specs)
├── manage.py
├── .env            # banco ainda apontando para PostgreSQL — MUDAR para SQLite
└── pyproject.toml
```

## Stack identificada

| Camada | Tecnologia |
|---|---|
| Backend | Django + DRF + SimpleJWT |
| API Docs | drf-spectacular (Swagger + ReDoc) |
| Auth REST | dj-rest-auth |
| DB (prod) | PostgreSQL |
| DB (local/dev) | **SQLite** — a configurar |
| Frontend | Django Templates + static files |
| Gerenciador de deps | uv |

## Observações importantes
- Usuário **não autoriza commits** — nunca commitar sem permissão explícita
- Banco local deve ser **SQLite** — `.env` precisa ser atualizado
- Projeto ainda **não sobe** — falta migrate e ajuste do banco
