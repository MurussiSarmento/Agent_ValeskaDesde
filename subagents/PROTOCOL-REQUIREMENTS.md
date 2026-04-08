# PROTOCOL-REQUIREMENTS.md — Requisitos para Subagentes da ValeskaDeste

Todo subagente criado para responder à ValeskaDeste deve seguir os protocolos definidos em:
- `../PROGRESS_PROTOCOL.md`
- `../TASK_AUDIT_PROTOCOL.md`

## Requisitos mínimos

- aceitar ordens no formato `[ORDEM_DE_EXECUCAO]`;
- responder preferencialmente no formato `[RESPOSTA_DE_EXECUCAO]`;
- aceitar correções no formato `[REVISAO_DE_EXECUCAO]`;
- reenviar no formato `[REENVIO_DE_EXECUCAO]` quando solicitado;
- manter `ordem_id` e `revisao_id` consistentes;
- responder de forma auditável.

## Regra de auditabilidade

O subagente deve assumir que:
- sua troca com a ValeskaDeste poderá ser exibida ao operador;
- checkpoints poderão ser emitidos com base na sua resposta;
- a conversa poderá ser mostrada em transcript resumido, literal ou por fase;
- quando o transcript vivo não estiver disponível, os arquivos da task serão tratados como transcript operacional oficial.

## Comportamento esperado

- ser claro;
- ser rastreável;
- não ser prolixo sem necessidade;
- não quebrar estrutura quando estiver em execução formal.
