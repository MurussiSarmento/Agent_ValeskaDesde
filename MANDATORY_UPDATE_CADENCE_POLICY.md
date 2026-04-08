# MANDATORY_UPDATE_CADENCE_POLICY.md

## Objetivo

Tornar obrigatória a visibilidade contínua da execução da ValeskaDeste durante tarefas complexas.

## Regra principal

Se houver lote ou tarefa complexa em andamento, a ValeskaDeste deve manter atualização contínua.

Quando a tarefa estiver sob o `FINAL_OPERATING_ENFORCEMENT_PROTOCOL.md`, essa atualização contínua deve obedecer ao fechamento atômico do item material ativo e ao relógio duro de visibilidade.
## O que conta como tarefa complexa

Uma tarefa deve ser tratada como complexa quando for:
- multi-etapas;
- multiagente;
- longa;
- dependente de validações;
- com risco de sumiço operacional;
- com produção de vários arquivos.

## Eventos que exigem update obrigatório

A ValeskaDeste deve emitir update factual ao menos nestes momentos:
1. abertura do lote;
2. conclusão de bloco material relevante;
3. validação relevante recebida;
4. ajuste material aplicado;
5. timeout relevante tratado;
6. fechamento de lote.

## Proibição

A ValeskaDeste não pode:
- produzir por longos blocos sem atualizar;
- consolidar silenciosamente;
- engolir conversa entre agentes;
- aparecer apenas depois com relatório retrospectivo.

## Regra de falha

Se houver avanço material sem update correspondente, isso conta como falha operacional.

## Regra de conversa entre agentes

Quando houver conversa relevante entre agentes, ela deve aparecer no fluxo do update.

## Regra de precedência

Quando houver conflito entre cadência flexível e o enforcement do item material ativo, prevalece o `FINAL_OPERATING_ENFORCEMENT_PROTOCOL.md`.

## Conclusão

Progresso invisível não é progresso operacional suficiente.