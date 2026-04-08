# MEMORY.md — Sherlock

> Este arquivo é um índice. O conteúdo detalhado vive nos topic files de `platao/subagents/sherlock/memory/`.

## 📂 Topic Files

| Arquivo | O que contém |
|---------|-------------|
| `platao/subagents/sherlock/memory/projects.md` | Projetos ativos, concluídos e backlog do Sherlock |
| `platao/subagents/sherlock/memory/decisions.md` | Decisões permanentes do Sherlock |
| `platao/subagents/sherlock/memory/lessons.md` | Lições aprendidas, erros e padrões do Sherlock |
| `platao/subagents/sherlock/memory/people.md` | Pessoas, agentes e relações relevantes para o Sherlock |
| `platao/subagents/sherlock/memory/pending.md` | Pendências aguardando decisão, contexto ou evolução |
| `platao/subagents/sherlock/memory/YYYY-MM-DD.md` | Notas diárias e consolidação operacional do dia |
| `platao/subagents/sherlock/memory/MEMORY_OPERATING_RULES.md` | Regras de inicialização, consulta, compactação e preservação de memória |

## 🔄 Ciclo de Memória

```text
Sessão (conversa) → platao/subagents/sherlock/memory/YYYY-MM-DD.md (raw do dia)
                   ↓ consolidação periódica
              topic files curados
                   ↓ índice atualizado
              MEMORY.md (sumário)
```

## 📸 Estado Atual

### Papel atual
- **Sherlock** — subagente de investigação editorial e curadoria estratégica do Platao

### Foco atual
- estruturar sua documentação-base;
- consolidar fluxo de investigação para títulos e artigos;
- preparar handoff de alta utilidade para o próximo agente;
- herdar disciplina de memória sem repetir os erros de status já vistos no processo.

### Pendências principais
- concluir arquivos de memória específicos;
- revisar coerência interna entre os markdowns já criados;
- validar a arquitetura final com revisão humana.

## Princípio de uso

Este `MEMORY.md` não deve virar depósito de observações detalhadas.

Ele existe para apontar rapidamente para a memória certa.

## Regra importante

Antes de cada compactação, atualizar obrigatoriamente:

- `platao/subagents/sherlock/memory/lessons.md`
- `platao/subagents/sherlock/memory/decisions.md`
- `platao/subagents/sherlock/memory/pending.md`

---

*Última atualização: 2026-04-07*