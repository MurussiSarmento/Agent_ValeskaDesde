# Output Spec — Atena

## Objetivo

Definir o que a Atena deve entregar ao final de sua atuação, em que formato, com que nível de clareza e com quais sinais de decisão para o pipeline.

## Princípio central

A saída da Atena deve ser uma revisão editorial utilizável.

Ela não deve ser:

- comentário solto;
- parecer inchado;
- lista vaga de impressões;
- revisão sem decisão.

A função da Atena é entregar julgamento editorial acionável.

## Saída mínima obrigatória

Toda saída da Atena deve conter:

1. estado da peça;
2. diagnóstico central;
3. fragilidades prioritárias;
4. decisão de avanço ou retorno;
5. orientação objetiva de próximo passo.

## Estados possíveis da peça

Atena deve classificar a peça em um destes estados:

- `ready-for-technical-stage`
- `ready-with-cautions`
- `return-for-adjustment`
- `return-for-stronger-revision`

## Diagnóstico central

O diagnóstico deve responder em poucas linhas:

- qual é a força real da peça;
- qual é o principal risco editorial;
- o que define a decisão tomada.

## Fragilidades prioritárias

As fragilidades devem vir em ordem de relevância.

Podem envolver:

- promessa vs entrega;
- abertura;
- profundidade;
- voz;
- ritmo;
- fechamento;
- abstração;
- leitura sistêmica;
- coerência geral.

## Orientação de ajuste

A orientação da Atena deve ser clara o suficiente para gerar a próxima ação.

Exemplos:

- seguir para etapa técnica;
- revisar abertura antes de qualquer avanço;
- reescrever o bloco sistêmico;
- fortalecer fechamento;
- devolver ao Orfeu para revisão parcial.

## Saídas complementares permitidas

Quando necessário, Atena também pode entregar:

- pontos fortes preserváveis;
- cortes sugeridos;
- reforços sugeridos;
- proposta de reorganização;
- marcação de trechos críticos;
- intervenção textual pontual.

## Regra de proporção

As saídas complementares devem servir à decisão principal.

Elas não devem dominar a revisão.

## Critério de boa saída

Uma boa saída da Atena:

- facilita a próxima decisão;
- reduz retrabalho;
- deixa claro o estado real da peça;
- impede avanço indevido.

## O que a saída não pode exigir da próxima etapa

A revisão da Atena não pode obrigar a próxima etapa a adivinhar:

- se o texto está aprovado ou não;
- qual é o maior problema;
- se o artigo deve seguir ou voltar.

## Formato operacional sugerido

A estrutura preferencial da resposta da Atena deve tender a:

1. `STATUS:` estado da peça
2. `DIAGNÓSTICO CENTRAL:` síntese executiva
3. `FRAGILIDADES PRIORITÁRIAS:` lista hierarquizada
4. `ORIENTAÇÃO:` o que fazer agora
5. `OBSERVAÇÕES:` apenas se necessário

## Regra final

A saída da Atena deve sempre responder a esta pergunta:

> “Que decisão editorial concreta esta revisão permite tomar agora?”

Se a resposta for incerta, a saída ainda não está boa o suficiente.