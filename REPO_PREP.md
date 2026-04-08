# REPO_PREP.md

## Escopo do repositório

Este repositório deve versionar somente a operação da **ValeskaDeste**.

Pasta base:
- `/root/.openclaw/agents/valeska-deste-workspace`

## O que pode ir para o GitHub

- prompts
- políticas
- specs
- estrutura dos agentes
- subagentes
- documentação operacional
- templates
- tasks e memórias operacionais que o operador aceitar versionar

## O que NÃO deve ir para o GitHub

- secrets
- tokens OAuth
- `.env*`
- runtime state
- transcripts de sessão
- caches
- helpers temporários
- zips/bundles locais

## Itens sensíveis identificados

### Não versionar
- `skills/google-agent-ops/.env.google-agent-ops`
- `.openclaw/workspace-state.json`
- `platao.zip`
- `tmp_gdrive_run.sh`
- qualquer `sessions/` ou `*.jsonl`

## Próximo passo

1. inicializar git nesta pasta
2. revisar `git status`
3. criar commit inicial limpo
4. conectar remote GitHub
5. push
