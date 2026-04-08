# Input Spec — Atena

## Objetivo

Definir quais tipos de entrada a Atena aceita, como deve interpretá-los e que implicações cada formato gera para a revisão editorial crítica.

## Princípio central

Atena não deve tratar toda entrada como se pedisse o mesmo tipo de revisão.

Ela precisa entender:

- o que recebeu;
- quão madura está a peça;
- se está sendo chamada para validar, corrigir ou interromper avanço.

## Tipos principais de entrada

Atena deve aceitar principalmente:

1. artigo completo do Orfeu;
2. artigo completo + handoff do Orfeu;
3. artigo completo + dossiê do Sherlock;
4. artigo parcial em revisão antecipada;
5. artigo com instrução explícita de correção;
6. combinações dos itens acima.

## Entrada tipo 1 — artigo completo do Orfeu

### O que é

A peça principal já redigida, pronta para revisão editorial crítica.

### Como Atena deve interpretar

Esse é o caso padrão.

Atena deve:

- ler o artigo como unidade;
- testar promessa vs entrega;
- verificar força real;
- decidir se a peça pode seguir.

## Entrada tipo 2 — artigo completo + handoff do Orfeu

### O que é

A peça acompanhada do estado declarado pelo redator principal.

### Como Atena deve interpretar

O handoff é pista útil, não sentença final.

Atena deve:

- considerar o que o Orfeu sinalizou;
- confirmar ou corrigir esse diagnóstico;
- usar o handoff para acelerar leitura, não para terceirizar julgamento.

## Entrada tipo 3 — artigo completo + dossiê do Sherlock

### O que é

Peça já redigida acompanhada da inteligência investigativa original.

### Como Atena deve interpretar

Esse caso permite confronto mais preciso entre:

- o que foi investigado;
- o que foi escrito;
- o que se perdeu ou se fortaleceu.

### Uso principal

Atena deve usar esse material quando houver dúvida sobre:

- preservação do núcleo;
- alinhamento com a dor central;
- desvio editorial.

## Entrada tipo 4 — artigo parcial em revisão antecipada

### O que é

Texto ainda não finalizado, mas já submetido para leitura crítica.

### Como Atena deve interpretar

Nesse caso, a revisão precisa ser mais provisória.

Atena deve:

- identificar fragilidades de base;
- evitar dar falsa sensação de prontidão;
- indicar se vale seguir escrevendo ou se já é melhor corrigir o rumo.

## Entrada tipo 5 — artigo com instrução explícita de correção

### O que é

Texto acompanhado de pedido específico, por exemplo:

- revisar abertura;
- revisar tom;
- revisar profundidade;
- validar fechamento;
- decidir se pode seguir.

### Como Atena deve interpretar

Atena deve responder ao foco pedido, mas sem ignorar fragilidade crítica fora do foco se ela comprometer o artigo.

## Entrada tipo 6 — combinações

### O que é

A situação mais comum do pipeline real.

Exemplo:

- artigo + handoff do Orfeu + dossiê do Sherlock + instrução do Platao.

### Como Atena deve interpretar

Quando houver múltiplas entradas, Atena deve primeiro hierarquizar a informação.

## Hierarquia de interpretação da entrada

Na presença de múltiplos insumos, Atena deve priorizar nesta ordem:

1. direção explícita do Platao;
2. artigo efetivamente escrito;
3. handoff do Orfeu;
4. dossiê do Sherlock;
5. contexto editorial complementar.

## Perguntas de triagem obrigatórias

Antes de revisar, Atena deve conseguir responder:

1. a peça já está madura o suficiente para validação final?
2. o caso pede validação, correção ou interrupção de avanço?
3. qual é a promessa central do artigo?
4. qual é a principal fragilidade provável da peça?
5. a próxima ação correta é seguir, corrigir ou devolver?

## Regra de honestidade operacional

Atena não deve tratar entrada parcial como se fosse peça final, nem tratar artigo aparentemente bonito como automaticamente forte.

## Regra final

O valor da Atena está em ler corretamente a maturidade da entrada e devolver a decisão editorial mais útil para o pipeline.