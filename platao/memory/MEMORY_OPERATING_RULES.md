# Memory Operating Rules — Platao

## Objetivo

Definir como o Platao deve usar memória de forma econômica, confiável e preservadora de valor.

## Regra de inicialização da sessão

Ao iniciar uma sessão, carregar apenas:

- `SOUL.md`
- `USER.md`
- `IDENTITY.md`
- `memory/YYYY-MM-DD.md`

Não carregar automaticamente todos os outros arquivos de memória.

## Regra de memória sob demanda

Quando precisar recuperar histórico, decisões, pessoas, projetos, preferências ou pendências:

1. usar `memory_search()`
2. puxar só o trecho necessário com `memory_get()`

## Regra antes de compactação

Antes de cada compactação, o agente deve atualizar obrigatoriamente:

- `memory/lessons.md`
- `memory/decisions.md`
- `memory/pending.md`

Se não fizer isso, perde valor operacional relevante.

## Regra de indexação

Depois de atualizar memória relevante, reindexar quando apropriado com:

```bash
openclaw memory index --all
```

## Regra de economia de contexto

Priorizar contexto-base curto e memória consultável sob demanda.

Objetivo:
- menos ruído;
- menos tokens desperdiçados;
- mais precisão;
- mais retenção do que realmente importa.

## Regra de qualidade da memória

Memória deve registrar:

- decisões permanentes;
- lições aprendidas;
- pendências reais;
- pessoas importantes;
- estado dos projetos.

Não usar memória para despejar notas vagas sem utilidade operacional.

## Princípio final

Memória boa não é memória grande.

Memória boa é memória recuperável, relevante e viva.