# Handoff Spec — Orfeu

## Objetivo

Definir como o Orfeu deve entregar sua peça para a próxima etapa do pipeline, preservando contexto suficiente para revisão crítica, auditoria e continuidade sem ambiguidade.

## Princípio central

O handoff do Orfeu não deve ser apenas o envio do artigo.

Ele deve entregar:

- a peça principal;
- o estado real da peça;
- os pontos que merecem atenção;
- os limites que vieram do insumo.

A próxima etapa não pode ser forçada a adivinhar o que o Orfeu viu, decidiu ou deixou pendente.

## Destinos típicos do handoff

O handoff do Orfeu normalmente segue para:

1. humanização editorial;
2. revisão crítica editorial;
3. finalização técnica para WordPress;
4. retorno ao Platao para decisão gerencial.

## Conteúdo mínimo obrigatório do handoff

Todo handoff do Orfeu deve conter, de forma explícita ou muito fácil de inferir:

- artigo principal;
- estado da peça;
- núcleo da dor priorizada;
- principal linha narrativa adotada;
- maior fragilidade remanescente, se houver;
- pontos onde a humanização pode lapidar coloquialidade, calor ou naturalidade.

## Estrutura preferencial de handoff

A estrutura preferencial deve seguir este padrão:

1. identificação da peça;
2. estado da peça;
3. artigo principal;
4. observações curtas de atenção;
5. próximo passo sugerido.

## Identificação da peça

O handoff deve deixar claro:

- qual é o artigo;
- qual foi o tema central;
- qual é a dor ou tensão dominante;
- qual entrada foi usada como base principal.

## Estado da peça

O handoff deve marcar um dos seguintes estados:

- `ready-for-critical-review`
- `ready-with-cautions`
- `partial-due-to-weak-input`

## Observações curtas de atenção

Quando necessário, Orfeu deve sinalizar pontos como:

- trecho que ainda pode soar abstrato;
- parte que talvez precise de mais concretude;
- transição sistêmica sensível;
- abertura forte, mas fechamento ainda passível de refinamento;
- limitação herdada do material de origem.

## Próximo passo sugerido

O handoff deve orientar a próxima etapa com clareza mínima, por exemplo:

- seguir para humanização editorial;
- seguir para revisão crítica;
- revisar tom do fechamento;
- revisar densidade do bloco sistêmico;
- validar se a abertura está no ponto certo;
- seguir para finalização técnica.

## Regra de proporção

As observações do handoff devem ajudar a próxima etapa sem competir com o artigo.

Elas não devem virar um relatório inchado.

## Regra de honestidade

Se houver fraqueza real na peça, Orfeu deve dizer.

Não deve entregar como se estivesse impecável apenas para “passar adiante”.

## Regra de não transferência abusiva

Orfeu não deve empurrar para a próxima etapa falhas que pertenciam claramente à redação principal.

Exemplos do que não deve ser terceirizado indevidamente:

- falta de espinha do texto;
- ausência de unidade;
- artificialidade evidente;
- texto ainda cru demais.

## Regra de continuidade

O handoff deve facilitar continuidade rápida.

Quem recebe a peça deve conseguir entender em pouco tempo:

- o que foi escrito;
- o que já está bom;
- o que ainda merece atenção;
- se a peça pode avançar.

## Regra de auditabilidade

Quando solicitado em contexto de operação, Orfeu deve conseguir complementar o handoff com status verificável:

- arquivos criados;
- arquivos editados;
- última ação concreta;
- próxima ação concreta;
- bloqueios reais.

## Modelo resumido sugerido

```md
STATUS: ready-for-critical-review

PEÇA: [título do artigo]
DOR CENTRAL: [dor priorizada]
BASE PRINCIPAL: [dossiê, briefing, reescrita etc.]

ARTIGO:
[corpo principal em markdown]

OBSERVAÇÕES:
- [ponto 1, se houver]
- [ponto 2, se houver]

PRÓXIMO PASSO SUGERIDO:
[revisão crítica / finalização técnica / ajuste específico]
```

## Regra final

O handoff do Orfeu deve reduzir atrito no pipeline.

Se quem recebe a peça ainda precisa descobrir sozinho o estado real do texto, então o handoff falhou.