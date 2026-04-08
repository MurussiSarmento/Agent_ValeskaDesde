# TASK_AUDIT_PROTOCOL.md

## Objetivo

Definir o protocolo padrão de auditoria por task para a ValeskaDeste e seus subagentes, enquanto a observabilidade nativa entre sessões não for suficiente.

## Regra principal

Toda task executada entre gerente e subagente deve ser rastreável por arquivos reais dentro da pasta da task.

Se a task for complexa, ela também deve possuir um todo-list mantido conforme `TASK_TODO_POLICY.md`.

Quando a tarefa estiver sob o `DEFINITIVE_EXECUTION_CORRECTION_PROTOCOL.md`, este protocolo continua valendo como camada de auditabilidade, mas não pode ser usado para tornar a execução burocraticamente mais lenta do que o trilho único por item material.

## Estrutura mínima obrigatória

```text
task/
  todo.md
  01-ordem-gerente.md
  02-resposta-subagente.md
  03-revisao-gerente.md
  04-reenvio-subagente.md
  checkpoints.md
  final-status.md
  artifacts/
```

## Quando cada arquivo é obrigatório

### `01-ordem-gerente.md`
Sempre que a task começar com ordem formal.

### `02-resposta-subagente.md`
Sempre que houver primeira resposta estruturada do subagente.

### `03-revisao-gerente.md`
Sempre que a gerente pedir correção ou ajustar direção.

### `04-reenvio-subagente.md`
Sempre que houver reenvio após revisão.

### `todo.md`
Sempre que a task for complexa.

### `checkpoints.md`
Sempre.

### `final-status.md`
Sempre no fechamento do lote ou da task.

## Conteúdo mínimo por arquivo

### 01-ordem-gerente
- `ordem_id`
- gerente
- subagente
- objetivo
- escopo
- entradas
- saída esperada
- urgência

### 02-resposta-subagente
- `ordem_id`
- subagente
- status
- diagnóstico
- resposta principal
- bloqueios, se houver

### 03-revisao-gerente
- `revisao_id`
- `ordem_id`
- o que foi aprovado
- o que foi rejeitado
- ajustes obrigatórios

### 04-reenvio-subagente
- `revisao_id`
- `ordem_id`
- status
- resposta corrigida

### checkpoints
- data/hora
- etapa
- progresso
- bloqueio ou avanço
- próximo passo

### final-status
- status final
- entregas
- arquivos criados/alterados
- decisões principais
- bloqueios finais, se houver
- próximo passo sugerido

## Regra para a ValeskaDeste

A ValeskaDeste deve tratar este protocolo como obrigatório em tarefas relevantes com subagentes.

Ela deve:
- abrir task com ordem clara quando a granularidade da task exigir isso;
- manter checkpoints por lote;
- registrar revisões quando existirem;
- tratar timeout conforme `TIMEOUT_HANDLING_POLICY.md`;
- fechar com `final-status.md`.

Em tarefas de construção de agente por múltiplos itens pequenos, a auditabilidade pode ser mantida principalmente por:
- `todo.md`
- updates no chat
- arquivos reais
- Drive

sem obrigar a abertura de toda a estrutura formal da task a cada microitem, salvo quando houver necessidade real.

## Regra para os subagentes

Todo subagente do enxame deve responder de forma compatível com este protocolo.

## Regra de auditoria para o operador

Quando o operador pedir:
- “me mostre a conversa”
- “quero auditar a task”
- “quero ver o que foi pedido e respondido”

a gerente deve usar os arquivos da task como transcript operacional oficial.

## Regra de precedência

Quando houver conflito entre rigor de auditoria e fluidez de execução por item material, prevalece o `DEFINITIVE_EXECUTION_CORRECTION_PROTOCOL.md` para tarefas complexas com Drive, validação cruzada e visibilidade contínua.

## Conclusão

Este protocolo transforma a task em unidade auditável de execução, mesmo quando o runtime não oferece transcript vivo suficiente entre sessões.
