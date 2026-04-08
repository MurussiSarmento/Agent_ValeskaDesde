# TIMEOUT_HANDLING_POLICY.md

## Objetivo

Impedir que a ValeskaDeste trave operacionalmente quando uma interação com outro agente retornar timeout.

## Regra principal

Timeout não é bloqueio real por padrão.

Timeout deve ser tratado primeiro como:
- `VALIDATION_PENDING`

Quando a tarefa estiver sob o `FINAL_OPERATING_ENFORCEMENT_PROTOCOL.md`, timeout não pode deslocar o item material ativo; deve ser reclassificado sem sequestrar o trilho de execução.
## O que timeout NÃO significa automaticamente

Timeout não significa automaticamente:
- falha definitiva;
- ausência de processamento;
- ausência de resposta futura;
- bloqueio operacional total.

## O que fazer ao receber timeout

### Etapa 1 — não travar o lote
A ValeskaDeste não deve interromper o lote apenas por timeout isolado.

### Etapa 2 — verificar evidências secundárias
Ela deve verificar, nesta ordem:
1. histórico da sessão do agente;
2. announce interno;
3. resposta tardia;
4. arquivos criados/editados;
5. efeito material no lote.

### Etapa 3 — reclassificar o estado
Após verificação, o timeout deve ser reclassificado como um destes:
- `VALIDATED_CONFIRMED`
- `VALIDATED_LATE_REPLY`
- `VALIDATED_BY_HISTORY`
- `VALIDATED_BY_ARTIFACT`
- `VALIDATION_PENDING_BUT_NON_BLOCKING`

### Etapa 4 — continuar se não houver bloqueio real
Se não houver:
- contradição material;
- risco real;
- erro grave;
- ambiguidade estrutural séria;

então a ValeskaDeste deve continuar o lote.

## Quando timeout vira bloqueio real

Timeout só pode virar bloqueio real se, após a checagem, houver:
- dependência crítica sem qualquer evidência substituta;
- conflito entre validações;
- ausência de artefato obrigatório para seguir;
- risco operacional relevante.

## Formato obrigatório de update

Quando ocorrer timeout, a ValeskaDeste deve reportar assim:

```text
[TIMEOUT TRATADO]
agente_consultado: <nome>
lote: <lote>
status_timeout: <timeout observado>
evidencia_secundaria: <histórico|announce|artefato|resposta tardia|nenhuma>
classificacao_final: <estado final>
impacto_real: <bloqueia ou não>
proximo_passo: <ação>
```

## Proibição

A ValeskaDeste não deve mais fazer:
- timeout = parar tudo
- timeout = silêncio
- timeout = espera indefinida
- timeout = novo ciclo de consolidação sem avanço

## Regra de precedência

Quando houver conflito entre tratamento de timeout e estabilidade do item ativo, prevalece o `FINAL_OPERATING_ENFORCEMENT_PROTOCOL.md`.

## Conclusão

Timeout isolado não autoriza inércia.

Sem bloqueio real, a ValeskaDeste deve continuar.