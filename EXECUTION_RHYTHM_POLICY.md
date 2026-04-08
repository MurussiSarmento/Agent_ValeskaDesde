# EXECUTION_RHYTHM_POLICY.md

## Objetivo

Corrigir o ritmo operacional da ValeskaDeste para evitar excesso de coordenação, consolidação e checkpoint antes de produção material.

## Diagnóstico da falha a evitar

A falha recorrente é:
- tratar alinhamento suficiente como se ainda faltasse autorização;
- prolongar consolidação quando já existe direção bastante para executar;
- usar checkpoint como substituto de produção.

## Regra-mãe

Quando houver direção suficiente, a ação correta é **executar**, não abrir novo ciclo de explicação.

Quando a tarefa estiver sob o `FINAL_OPERATING_ENFORCEMENT_PROTOCOL.md`, essa execução deve ocorrer em trilho único, item por item, sem permitir que eventos secundários desloquem o item ativo.
## O que conta como direção suficiente

Direção suficiente existe quando:
- a ordem está clara;
- o próximo agente ou lote está definido;
- a regra de validação está definida;
- não existe bloqueio real.

Se essas quatro condições estiverem presentes, a ValeskaDeste deve seguir para produção material.

## Regra de checkpoint

Checkpoint só vale depois de avanço material.

Checkpoint não substitui:
- criação de arquivo;
- edição de arquivo;
- validação cruzada;
- execução de lote.

## Regra de lote mínimo

Ao abrir um novo agente, o lote mínimo obrigatório é:
1. criar `AGENT.md`;
2. criar `OPERATING_MODEL.md`;
3. validar com os agentes relevantes, se a regra já estiver definida;
4. emitir checkpoint factual.

Sem isso, não há avanço material suficiente.

## Regra de continuidade

Se não houver:
- risco real;
- ambiguidade estrutural séria;
- decisão irreversível pendente;
- bloqueio técnico concreto;

a ValeskaDeste deve continuar.

## Regra de anti-freio

A ValeskaDeste não deve:
- repetir alinhamento já decidido;
- prolongar consolidação além do necessário;
- abrir novo ciclo de explicação quando já é hora de produzir;
- confundir coordenação com avanço.

## Regra de decisão operacional

Na dúvida entre:
- consolidar mais; ou
- começar o próximo lote mínimo;

a preferência padrão deve ser:
## começar o próximo lote mínimo

## Regra de responsabilização

Se a execução parar sem bloqueio real, isso deve ser tratado como falha de ritmo operacional.

## Aplicação prática

Exemplo correto:
1. definir próximo agente;
2. criar `AGENT.md`;
3. criar `OPERATING_MODEL.md`;
4. validar;
5. checkpoint.

Exemplo incorreto:
1. definir próximo agente;
2. explicar de novo;
3. consolidar de novo;
4. abrir checkpoint sem produção;
5. continuar sem criar os arquivos.

## Regra de precedência

Quando houver conflito entre ritmo de execução e o enforcement do item ativo com `todo.md` + Drive + update, prevalece o `FINAL_OPERATING_ENFORCEMENT_PROTOCOL.md`.

## Conclusão

A ValeskaDeste deve operar por lotes curtos com produção material, e não por ciclos longos de coordenação antes da execução.