# YOAST_CONSECUTIVE_SENTENCE_GATE

## Objetivo

Impedir que o artigo seja publicado com o erro de frases consecutivas repetidas detectado pelo Yoast.

## Regra

Antes da publicação, o fluxo deve rodar uma checagem agressiva de frases consecutivas no body final do WordPress.

## Heurística mínima obrigatória

A análise deve considerar como suspeitas:
- 3 ou mais frases seguidas começando com a mesma palavra
- sequências de frases curtas em cascata com mesmo início semântico
- listas falsas em parágrafos quebrados que o Yoast pode interpretar como repetição
- blocos como:
  - "A que... A que... A que..."
  - "Talvez... Talvez... Talvez..."
  - "Vai... Vai... Vai..."
  - "É... É... É..."
  - "Como se... Como se... Como se..."

## Regra de bloqueio

Se houver suspeita razoável de alerta do Yoast nessa dimensão, o artigo não pode ser publicado ainda.

## Regra operacional

Hermes deve tratar esse teste como gate pré-publicação real, e não como ajuste cosmético pós-publicação.
