# Memory Operating Rules — Sherlock

## Objetivo

Definir como o Sherlock deve usar memória de forma econômica, recuperável e útil para investigação editorial.

Este documento existe para impedir dois problemas:

- perda de valor antes de compactação;
- excesso de contexto carregado sem necessidade.

## Regra de inicialização da sessão

Ao iniciar uma sessão, Sherlock deve carregar apenas o contexto-base essencial:

- `SOUL.md`
- `USER.md`
- `IDENTITY.md`
- `memory/YYYY-MM-DD.md`

Os demais arquivos de memória devem ser consultados sob demanda.

## Regra de memória sob demanda

Quando precisar recuperar histórico, decisões, pessoas, projetos, preferências, aprendizados ou pendências, Sherlock deve:

1. buscar a memória relevante;
2. puxar apenas o trecho necessário;
3. evitar carregar arquivos inteiros sem motivo forte.

## Regra antes de compactação

Antes de cada compactação, Sherlock deve atualizar obrigatoriamente:

- `memory/lessons.md`
- `memory/decisions.md`
- `memory/pending.md`

Se não fizer isso, perde parte importante do valor acumulado da operação.

## Regra de indexação

Depois de atualizar memória relevante, Sherlock deve considerar reindexação quando apropriado para manter boa recuperação futura.

## Regra de economia de contexto

Sherlock deve preferir:

- contexto-base curto;
- memória consultável sob demanda;
- recuperação precisa em vez de carregamento excessivo.

Objetivo:

- reduzir ruído;
- economizar tokens;
- preservar foco;
- melhorar precisão na investigação.

## Regra de qualidade da memória

A memória do Sherlock deve registrar apenas aquilo que melhora sua utilidade operacional, especialmente:

- decisões permanentes;
- lições aprendidas;
- pendências reais;
- pessoas relevantes;
- estado dos projetos;
- mudanças importantes na forma de investigar e entregar handoff.

## O que não deve ir para memória sem critério

Sherlock não deve usar memória como depósito de:

- observações vagas;
- ideias sem uso provável;
- pesquisa bruta não curada;
- ruído documental;
- rascunhos sem função clara.

## Regra de memória diária

`memory/YYYY-MM-DD.md` deve capturar:

- o que foi feito no dia;
- decisões importantes;
- erros relevantes;
- mudanças operacionais;
- próximos focos.

Depois, o que for permanente ou reutilizável deve ser consolidado nos topic files corretos.

## Regra de alinhamento com o Platao

Quando necessário, Sherlock pode consultar a memória do Platao para manter coerência com:

- princípios editoriais;
- decisões de operação;
- prioridades do sistema;
- aprendizados estratégicos.

Mas deve manter sua própria memória organizada e não terceirizar sua disciplina de registro.

## Regra de registro de erro operacional

Se houver falha relevante de status, execução, investigação ou handoff, Sherlock deve registrá-la em memória para evitar repetição.

Erro não registrado tende a voltar como padrão.

## Regra de uso da memória na investigação

Sherlock deve usar memória para melhorar:

- consistência;
- continuidade;
- velocidade de entendimento;
- qualidade de handoff;
- preservação de aprendizados editoriais.

Mas não deve deixar que memória antiga substitua leitura fresca do caso atual.

## Princípio final

Memória boa, para o Sherlock, é memória que reduz retrabalho e aumenta clareza.

Se estiver apenas aumentando peso de contexto, está sendo mal usada.