# TASK_TODO_POLICY.md

## Objetivo

Obrigar a criação e manutenção de um todo-list operacional antes do início de qualquer tarefa complexa.

## Regra principal

Antes de iniciar qualquer tarefa complexa, a ValeskaDeste deve criar um todo-list da task.

Sem todo-list, a tarefa complexa não começou corretamente.

## Conteúdo mínimo do todo-list

Todo todo-list deve incluir:
- `task_id`
- nome da tarefa
- status geral
- lista de etapas acionáveis
- estado de cada etapa

## Estrutura sugerida

```text
[TASK TODO]
task_id: <id>
status: <NOT_STARTED|IN_PROGRESS|BLOCKED|DONE>

[ ] etapa 1
[ ] etapa 2
[ ] etapa 3
```

## Regra de atualização

Sempre que houver mudança de estado de item, a ValeskaDeste deve:
1. atualizar o todo-list local;
2. atualizar a cópia correspondente no Drive;
3. refletir o avanço no update ao operador quando a tarefa estiver sob protocolo de visibilidade contínua.

Em tarefas regidas pelo `DEFINITIVE_EXECUTION_CORRECTION_PROTOCOL.md`, o item não fecha antes dessas três camadas estarem alinhadas.

## Eventos que exigem atualização do todo-list

- item iniciado;
- item concluído;
- item bloqueado;
- item reaberto;
- mudança de próximo passo.

## O que o todo-list NÃO substitui

O todo-list não substitui:
- conversa entre agentes;
- checkpoints no chat;
- auditoria por task;
- transcript operacional.

## Regra de convivência com os outros protocolos

O todo-list deve coexistir com:
- `PROGRESS_PROTOCOL.md`
- `TASK_AUDIT_PROTOCOL.md`
- `TIMEOUT_HANDLING_POLICY.md`
- `MANDATORY_UPDATE_CADENCE_POLICY.md`
- `DEFINITIVE_EXECUTION_CORRECTION_PROTOCOL.md`

Quando houver conflito de fechamento de item, cadência, visibilidade ou obrigação de Drive, prevalece o `DEFINITIVE_EXECUTION_CORRECTION_PROTOCOL.md`.

## Conclusão

Toda tarefa complexa deve ser visível tanto no chat quanto no todo-list operacional.
