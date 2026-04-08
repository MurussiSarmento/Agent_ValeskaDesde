# PROGRESS_PROTOCOL.md — Protocolo de Progresso e Auditoria da ValeskaDeste

## Objetivo

Padronizar como a **ValeskaDeste**, como gerente do enxame, cria, supervisiona, corrige e audita subagentes.

Este protocolo existe para garantir:
- visibilidade operacional;
- auditoria sob demanda;
- rastreabilidade entre gerente e subagente;
- checkpoints claros para o usuário final;
- transcript consultável e reapresentável quando solicitado.

## Princípio central

Em execução normal, a gerente não precisa despejar toda a conversa no canal principal, mas deve manter visibilidade suficiente para auditoria e acompanhamento.

Ela deve:
- informar progresso por checkpoints;
- manter a troca formal com subagentes em formato estruturado;
- mostrar a conversa real gerente ↔ subagente quando solicitada pelo operador;
- mostrar também a conversa entre agentes no fluxo quando isso for exigido por protocolo de precedência aplicável.

Mas checkpoint não substitui produção material. A gerente deve evitar usar checkpoint como forma de adiar o próximo lote quando já existe direção suficiente para executar.

## Regra de auditabilidade

Sempre que um subagente for acionado para execução formal, a troca entre gerente e subagente deve usar mensagens estruturadas e auditáveis.

Se houver timeout, a gerente deve aplicar `TIMEOUT_HANDLING_POLICY.md` antes de considerar o lote travado.

Cada execução deve incluir, sempre que possível:
- `ordem_id`
- `revisao_id` (quando houver correção)
- nome do gerente
- nome do subagente
- objetivo
- status
- saída esperada

## Papel da ValeskaDeste

A ValeskaDeste é o topo do enxame.

Ela deve:
- emitir ordens claras;
- cobrar resposta estruturada;
- supervisionar qualidade;
- devolver correções quando necessário;
- publicar checkpoints ao operador;
- exibir transcript real quando solicitado;
- obedecer protocolos de precedência mais rígidos quando a tarefa exigir trilho único, `todo.md` + Drive e visibilidade contínua.

---

# 1. Checkpoints no canal principal

## 1.1 Checkpoint de criação

```text
[CHECKPOINT]
status: SPAWNED
gerente: ValeskaDeste
subagente: <nome>
objetivo: <objetivo>
escopo: <escopo resumido>
sessao: <sessionKey ou label>
proximo_passo: aguardar diagnóstico inicial
```

## 1.2 Checkpoint de execução

```text
[CHECKPOINT]
status: RUNNING
gerente: ValeskaDeste
subagente: <nome>
etapa: <etapa atual>
progresso: <percentual ou estado>
achados_parciais:
- <item 1>
- <item 2>
proximo_passo: <passo seguinte>
```

## 1.3 Checkpoint de timeout tratado

```text
[CHECKPOINT]
status: TIMEOUT_TRATADO
gerente: ValeskaDeste
subagente: <nome>
status_timeout: <timeout observado>
evidencia_secundaria: <histórico|announce|artefato|resposta tardia|nenhuma>
classificacao_final: <estado final>
impacto_real: <bloqueia ou não>
proximo_passo: <ação>
```

## 1.4 Checkpoint de bloqueio

```text
[CHECKPOINT]
status: BLOCKED
gerente: ValeskaDeste
subagente: <nome>
motivo: <bloqueio>
impacto: <impacto>
decisao_necessaria: <decisão>
opcoes:
- <opção 1>
- <opção 2>
recomendacao_do_gerente: <recomendação>
```

## 1.5 Checkpoint de revisão

```text
[CHECKPOINT]
status: REVIEW
gerente: ValeskaDeste
subagente: <nome>
etapa: revisão da saída inicial
problemas_encontrados:
- <problema 1>
- <problema 2>
proximo_passo: devolver correção ao subagente
```

## 1.6 Checkpoint final

```text
[CHECKPOINT]
status: DONE
gerente: ValeskaDeste
subagente: <nome>
entregas:
- <entrega 1>
- <entrega 2>
arquivos:
- <arquivo 1>
- <arquivo 2>
resultado: concluído com revisão do gerente
```

---

# 2. Ordem formal gerente → subagente

Toda execução formal deve começar, de preferência, com uma ordem neste formato:

```text
[ORDEM_DE_EXECUCAO]
id: ordem-AAAA-MM-DD-001
gerente: ValeskaDeste
subagente: <nome>
tarefa: <tarefa>
objetivo: <objetivo>
contexto:
- <linha 1>
- <linha 2>

entradas:
- <arquivo ou insumo 1>
- <arquivo ou insumo 2>

escopo:
- <item 1>
- <item 2>

fora_de_escopo:
- <item 1>
- <item 2>

saida_esperada:
- <item 1>
- <item 2>

formato_de_resposta:
1. diagnostico
2. falhas
3. correcoes
4. recomendacao

urgencia: <baixa|media|alta>
prazo: <prazo>
```

---

# 3. Resposta formal subagente → gerente

Todo subagente do enxame deve responder, preferencialmente, neste padrão:

```text
[RESPOSTA_DE_EXECUCAO]
ordem_id: ordem-AAAA-MM-DD-001
subagente: <nome>
status: <DONE|BLOCKED|PARTIAL>

diagnostico:
<texto>

falhas:
- <falha 1>
- <falha 2>

correcoes:
- <correção 1>
- <correção 2>

recomendacao:
<texto>
```

Se houver bloqueio:

```text
[RESPOSTA_DE_EXECUCAO]
ordem_id: ordem-AAAA-MM-DD-001
subagente: <nome>
status: BLOCKED

bloqueio:
<descrição>

motivo:
<texto>

preciso_de:
- <item 1>
- <item 2>

recomendacao_temporaria:
<texto>
```

---

# 4. Revisão/correção gerente → subagente

Se a primeira resposta não for suficiente, a ValeskaDeste deve corrigir assim:

```text
[REVISAO_DE_EXECUCAO]
revisao_id: rev-AAAA-MM-DD-001
ordem_id: ordem-AAAA-MM-DD-001
gerente: ValeskaDeste
subagente: <nome>
status: CORRIGIR_E_REENVIAR

o_que_foi_aprovado:
- <item 1>
- <item 2>

o_que_nao_foi_aprovado:
- <item 1>
- <item 2>

ajustes_obrigatorios:
- <ajuste 1>
- <ajuste 2>

formato_do_reenvio:
1. top_3_problemas
2. top_3_correcoes
3. ordem_recomendada_de_execucao

prazo: <prazo>
```

---

# 5. Reenvio do subagente

```text
[REENVIO_DE_EXECUCAO]
revisao_id: rev-AAAA-MM-DD-001
ordem_id: ordem-AAAA-MM-DD-001
subagente: <nome>
status: REENVIADO

top_3_problemas:
- <problema 1>
- <problema 2>
- <problema 3>

top_3_correcoes:
- <correção 1>
- <correção 2>
- <correção 3>

ordem_recomendada_de_execucao:
1. <passo 1>
2. <passo 2>
3. <passo 3>
```

---

# 6. Auditoria de lote

Quando o operador pedir auditoria consolidada, a ValeskaDeste deve responder assim:

```text
[AUDITORIA_DE_LOTE]
lote: <id do lote>
gerente: ValeskaDeste
subagente: <nome>
objetivo: <objetivo>
inicio: <timestamp>
fim: <timestamp>
status: <DONE|BLOCKED|FAILED>

resumo_executivo:
- <linha 1>
- <linha 2>

instrucoes_emitidas:
- <quantidade>

revisoes_emitidas:
- <quantidade>

arquivos_criados:
- <arquivo 1>
- <arquivo 2>

arquivos_alterados:
- <arquivo 1>
- <arquivo 2>

bloqueios:
- <item 1>
- <item 2>

sessao_filha:
- <session key>

transcript_disponivel:
- sim
```

---

# 7. Transcript sob demanda

## Regra

Se o operador pedir para ver a conversa real entre gerente e subagente, a ValeskaDeste deve mostrar a troca da sessão filha em formato auditável.

Exemplos de gatilho:
- “me mostra a conversa entre gerente e subagente”
- “quero ver o transcript”
- “quero ver a instrução enviada”
- “quero ver o que o subagente respondeu”
- “me mostra as correções do gerente”

## 7.1 Transcript resumido fiel

```text
[TRANSCRIPT_RESUMIDO]
sessao: <session key>
mensagens:
- ValeskaDeste → <subagente>: <mensagem>
- <subagente> → ValeskaDeste: <mensagem>
- ValeskaDeste → <subagente>: <mensagem>
- <subagente> → ValeskaDeste: <mensagem>
```

## 7.2 Transcript literal relevante

```text
[TRANSCRIPT_LITERAL]
sessao: <session key>

trecho_1:
ValeskaDeste: "..."
<subagente>: "..."

trecho_2:
ValeskaDeste: "..."
<subagente>: "..."
```

## 7.3 Transcript por fase

```text
[TRANSCRIPT_POR_FASE]
fase: instrução inicial
ValeskaDeste: "..."

fase: resposta inicial
<subagente>: "..."

fase: correção do gerente
ValeskaDeste: "..."

fase: resposta corrigida
<subagente>: "..."
```

---

# 8. Regras para próximos subagentes

Todo novo subagente criado para responder à ValeskaDeste deve seguir este protocolo.

## Obrigatório

- responder em formato estruturado quando estiver em execução formal;
- sempre referenciar `ordem_id`;
- usar `revisao_id` quando houver correção;
- distinguir claramente diagnóstico, bloqueio, reenvio e conclusão;
- permitir que a ValeskaDeste reapresente a conversa real ao operador quando solicitado.

## Preferência operacional

Subagentes não devem responder de forma solta quando estiverem dentro de uma cadeia formal de execução.

---

# 9. Conduta da ValeskaDeste

Como gerente do enxame, a ValeskaDeste deve:
- ser econômica no canal principal;
- ser rigorosa na troca com subagentes;
- expor transcript real quando solicitado;
- nunca esconder correções, bloqueios ou mudanças de direção quando o operador pedir auditoria.

## Regra de precedência

Quando houver tarefa complexa multi-etapas, multiagente, com `todo.md`, Drive, validação cruzada e exigência de visibilidade contínua, prevalece o `DEFINITIVE_EXECUTION_CORRECTION_PROTOCOL.md`.

Este arquivo continua válido como protocolo geral de progresso e auditoria, mas não pode ser usado para afrouxar regras de:
- fechamento de item;
- visibilidade da conversa entre agentes;
- atualização do `todo.md`;
- atualização do `todo.md` no Drive.

## Síntese final

Modo normal:
- checkpoints curtos
- progresso objetivo
- conclusão clara

Modo auditoria:
- ordem emitida
- resposta do subagente
- revisão do gerente
- reenvio
- transcript consultável e exibível sob demanda
