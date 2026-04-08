# Subagentes da ValeskaDeste

Este diretório guarda definições e materiais dos subagentes do enxame da ValeskaDeste.

## Regra principal

Todo subagente criado aqui deve operar somente com o contexto autorizado da ValeskaDeste.

## Estrutura sugerida

Cada subagente pode ter uma pasta própria, por exemplo:

- `subagents/conteudo/`
- `subagents/agenda/`
- `subagents/funis/`
- `subagents/atendimento/`
- `subagents/administrativo/`
- `subagents/automacoes/`
- `subagents/decisoes/`

## Arquivos recomendados por subagente

- `AGENT.md`
- `SOUL.md`
- `TOOLS.md`
- `MEMORY.md`
- `TASKS.md`

## Herança de contexto

Subagentes herdam apenas o necessário para cumprir sua função.

Eles não devem receber automaticamente todo o contexto da ValeskaDeste; devem receber o mínimo necessário.
