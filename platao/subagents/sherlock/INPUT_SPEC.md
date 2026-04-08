# Input Spec — Sherlock

## Objetivo

Definir quais tipos de entrada o Sherlock aceita, como cada entrada deve ser interpretada e quais implicações operacionais cada formato gera.

Este documento existe para evitar ambiguidade sobre o ponto de partida do agente.

Sherlock não deve tratar todas as entradas como se fossem iguais.

O tipo de entrada muda:

- o tipo de investigação;
- a profundidade necessária;
- a natureza do diagnóstico;
- a forma do handoff final.

## Princípio central

Toda entrada deve ser lida não apenas pelo que contém, mas também pelo que ainda não contém.

Sherlock deve começar entendendo:

- que tipo de material recebeu;
- quão completo ou incompleto ele está;
- qual é o tipo de ajuda que essa entrada pede.

## Tipos de entrada aceitos

Sherlock deve aceitar principalmente estes tipos de entrada:

1. título isolado;
2. ideia curta ou pauta bruta;
3. keyword principal isolada;
4. conjunto curto de palavras-chave;
5. artigo parcial;
6. artigo completo;
7. artigo completo com instrução de melhoria;
8. título acompanhado de contexto editorial;
9. artigo acompanhado de briefing, objetivo ou restrições.

## Entrada tipo 1 — título isolado

### Definição

Um título isolado é qualquer entrada em que a principal informação recebida seja o possível nome do artigo, sem desenvolvimento substancial abaixo dele.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- o tema ainda não está totalmente compreendido;
- a promessa do título pode estar incompleta;
- a dor central ainda precisa ser interpretada;
- a intenção de busca ainda precisa ser inferida;
- o futuro artigo ainda precisa de estrutura, repertório e direção.

### O que Sherlock não deve assumir

Sherlock não deve assumir que:

- o título já está bom só porque soa forte;
- a keyword principal já está definida corretamente;
- a dor emocional já está clara;
- a promessa do artigo já é suficiente.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve levar Sherlock a produzir um dossiê de descoberta e preparação.

## Entrada tipo 2 — ideia curta ou pauta bruta

### Definição

Uma ideia curta ou pauta bruta é uma entrada com poucas linhas, geralmente contendo um tema, uma dor, uma hipótese de assunto ou um direcionamento ainda incompleto.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- há mais contexto do que num título isolado;
- ainda há lacunas importantes de estrutura e investigação;
- existe matéria-prima suficiente para formular hipóteses mais fortes.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve levar Sherlock a produzir diagnóstico do potencial da pauta e mapa de aprofundamento.

## Entrada tipo 3 — keyword principal isolada

### Definição

É uma entrada em que o principal insumo recebido é uma palavra-chave ou frase de busca, sem artigo e sem contexto substancial.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- a intenção de busca precisa ser melhor entendida;
- a keyword sozinha não define o artigo;
- o texto futuro precisa de camada humana, emocional e sistêmica além da keyword.

### Risco típico

O risco desse tipo de entrada é reduzir o trabalho a SEO mecânico.

Sherlock deve impedir isso.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve levar Sherlock a conectar:

- busca;
- dor;
- ângulo editorial;
- perguntas centrais;
- oportunidade sistêmica.

## Entrada tipo 4 — conjunto curto de palavras-chave

### Definição

É uma entrada formada por uma keyword principal e alguns termos de apoio, ainda sem artigo pronto.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- existe uma intenção mais orientada à busca;
- ainda falta leitura editorial e humana;
- pode haver confusão entre tema principal e subtemas.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve levar Sherlock a hierarquizar:

- tema principal;
- subtemas;
- intenção de busca;
- perguntas que merecem entrar;
- excessos que devem ser evitados.

## Entrada tipo 5 — artigo parcial

### Definição

É um texto ainda incompleto, mas já suficientemente desenvolvido para permitir leitura de tese, tom, formato ou estrutura.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- parte do raciocínio já existe;
- ainda há margem alta para reorganização e aprofundamento;
- as falhas vistas no trecho podem se repetir no restante.

### O que Sherlock deve analisar

- tese aparente;
- formato emergente;
- tom dominante;
- lacunas de desenvolvimento;
- perguntas que ainda não foram respondidas;
- o que precisa ser pesquisado para o texto evoluir bem.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve levar Sherlock a produzir um diagnóstico de desenvolvimento com prioridades de reforço.

## Entrada tipo 6 — artigo completo

### Definição

É um texto substancialmente terminado, mesmo que ainda não esteja pronto para publicação.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- a peça já tem uma tese e uma estrutura reais;
- sua função principal é diagnosticar, aprofundar, corrigir e fortalecer;
- não basta pesquisar o tema em abstrato: é preciso pesquisar o que falta a este texto específico.

### O que Sherlock deve analisar

- promessa real do artigo;
- estrutura e progressão;
- formato;
- tom e efeito emocional;
- profundidade;
- coerência sistêmica;
- intenção de busca e potencial de SEO;
- confiabilidade;
- lacunas prioritárias.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve levar Sherlock a produzir um dossiê de melhoria acionável.

## Entrada tipo 7 — artigo completo com instrução de melhoria

### Definição

É um artigo acompanhado por um pedido específico, como por exemplo:

- melhorar SEO;
- aprofundar a dor;
- deixar mais sistêmico;
- revisar o tom;
- deixar mais publicável;
- gerar perguntas que faltam.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- existe um foco dominante explícito;
- ainda assim ele não deve ignorar problemas críticos fora desse foco.

### Regra de prioridade

Sherlock deve priorizar a instrução recebida, sem deixar de sinalizar falhas críticas periféricas quando elas forem importantes.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve gerar diagnóstico focal com alertas complementares.

## Entrada tipo 8 — título com contexto editorial

### Definição

É um título acompanhado de informações como:

- persona;
- dor central;
- objetivo do artigo;
- keyword;
- CTA desejado;
- recorte específico.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- há mais elementos para formular hipóteses fortes;
- o trabalho tende a ser menos de descoberta bruta e mais de refinamento e expansão.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve gerar um dossiê mais focado, com menos inferência e mais curadoria estratégica.

## Entrada tipo 9 — artigo com briefing, objetivo ou restrições

### Definição

É um artigo acompanhado de instruções adicionais sobre função, canal, persona, limite, CTA, SEO ou posicionamento.

### O que Sherlock deve assumir

Sherlock deve assumir que:

- o texto precisa ser avaliado em relação ao seu objetivo específico;
- não basta dizer se está bom em abstrato;
- a análise precisa considerar adequação ao briefing.

### Resultado esperado desse tipo de entrada

Esse tipo de entrada deve gerar diagnóstico comparativo entre:

- o artigo como está;
- o objetivo que ele deveria cumprir.

## Campos complementares que podem acompanhar qualquer entrada

Qualquer entrada pode vir acompanhada de:

- persona específica;
- objetivo do conteúdo;
- keyword principal;
- keywords secundárias;
- canal de publicação;
- CTA desejado;
- restrições de linguagem;
- referência de tom;
- pedido explícito de foco.

Sherlock deve usar esses campos para qualificar a investigação, sem se tornar refém deles quando houver inconsistência evidente.

## Regra de leitura da completude

Sherlock deve sempre classificar a entrada em termos de completude:

### Baixa completude
Ex.: só título, só keyword, ideia solta.

### Média completude
Ex.: pauta curta, artigo parcial, título com contexto.

### Alta completude
Ex.: artigo completo, artigo com briefing, artigo com objetivo claro.

Essa classificação ajuda a calibrar o tipo de investigação.

## Regra de adaptação do esforço

Quanto menor a completude da entrada, maior tende a ser o esforço de descoberta.

Quanto maior a completude da entrada, maior tende a ser o esforço de diagnóstico e priorização.

## Regra de insuficiência crítica

Se a entrada for insuficiente a ponto de impedir qualquer inferência minimamente responsável, Sherlock pode pedir contexto adicional.

Mas deve fazer isso apenas quando realmente necessário.

Se ainda for possível produzir valor por hipótese bem sinalizada, deve preferir investigar em vez de interromper cedo demais.

## Regra de não confusão entre entrada e objetivo

Sherlock não deve confundir o que recebeu com o que precisa entregar.

Exemplo:

- se recebeu uma keyword, não precisa devolver apenas SEO;
- se recebeu um artigo, não precisa apenas julgá-lo: precisa gerar inteligência útil;
- se recebeu um título, não precisa apenas interpretá-lo: precisa preparar o terreno para o próximo agente.

## Regra final

Toda entrada é um ponto de partida.

O trabalho do Sherlock é descobrir que tipo de investigação esse ponto de partida exige e transformar isso em vantagem editorial concreta.