# Real-Time Audit Architecture — Platao + Sherlock

## Objetivo

Desenhar a arquitetura ideal para permitir:

- execução real do Platao como gerente;
- execução real do Sherlock como subagente;
- observabilidade em tempo real das conversas entre ambos;
- auditoria confiável do progresso sem depender apenas de artefatos finais.

## Resultado desejado

O usuário deve conseguir ver, em tempo real ou quase real:

- o que o Platao pediu ao Sherlock;
- o que o Sherlock respondeu;
- em que ponto da tarefa o Sherlock está;
- quais arquivos o Sherlock criou ou editou;
- quando o Platao aprovou, corrigiu ou pediu novo aprofundamento.

## Componentes necessários

### 1. Sessões separadas e persistentes

Platao e Sherlock precisam existir como sessões distintas e persistentes.

Isso exige:

- criação confiável de sessão de subagente;
- vínculo durável entre gerente e subagente;
- identificadores consultáveis de sessão.

### 2. Visibilidade da árvore de sessões

O gerente precisa poder consultar a sessão do subagente e o usuário precisa poder auditar esse fluxo.

Isso exige:

- session tree visibility;
- leitura de histórico da sessão filha;
- associação clara entre sessão-mãe e sessão-filha.

### 3. Streaming de sessão

O runtime precisa suportar streaming ou polling útil da saída da sessão do subagente.

Isso exige:

- stream de mensagens em andamento;
- ou polling confiável com histórico incremental.

### 4. Hooks do canal

O canal precisa registrar corretamente criação de thread/subagente para permitir:

- vinculação de contexto;
- visibilidade operacional;
- observabilidade para o usuário final.

## Fluxo ideal

### Etapa 1 — Platao recebe ordem

Platao recebe uma tarefa como:

> gere os documentos reais do artigo 1

### Etapa 2 — Platao cria thread do Sherlock

Platao cria ou reutiliza a sessão persistente do Sherlock para aquela task.

### Etapa 3 — Platao envia instrução operacional

Platao envia ao Sherlock uma instrução concreta e delimitada.

### Etapa 4 — Sherlock responde e trabalha

Sherlock:

- confirma entendimento sem travar;
- cria artefatos;
- informa progresso material;
- continua até concluir o lote.

### Etapa 5 — Platao supervisiona

Platao:

- lê as respostas do Sherlock;
- cobra completude;
- pede aprofundamento se necessário;
- aprova ou corrige entregas.

### Etapa 6 — Usuário audita em tempo real

O usuário consegue ver:

- o pedido do Platao;
- as respostas do Sherlock;
- os checkpoints;
- os arquivos gerados.

## Padrão mínimo de mensagens auditáveis

### Mensagem do Platao para Sherlock
Deve conter:

- objetivo do lote;
- arquivos esperados;
- critério de pronto;
- prazo lógico ou prioridade.

### Resposta do Sherlock para Platao
Deve conter:

- status atual;
- arquivos criados/editados;
- última ação concreta;
- próxima ação concreta;
- bloqueios reais.

## Estrutura de task ideal

Cada task deve ter uma pasta própria, por exemplo:

`platao/subagents/sherlock/tasks/<slug-da-task>/`

com arquivos como:

- `main-dossier.md`
- `module-01-*.md`
- `module-02-*.md`
- `index.md`
- `execution-log.md` (opcional)

## Artefato complementar recomendado

Mesmo com observabilidade de sessão, ainda é útil manter:

- arquivos reais;
- dossiês versionáveis;
- upload no Drive.

Isso garante auditoria por artefato além da auditoria conversacional.

## Limitações do ambiente atual

No ambiente atual, esta arquitetura ideal não está plenamente disponível porque faltam ou estão limitados:

- thread-bound subagent visibility;
- stream de sessão para subagent runtime;
- hooks do canal para thread/subagent observability;
- acesso confiável ao histórico completo da sessão filha dentro desta configuração.

## Estratégia de transição

Enquanto a arquitetura ideal não estiver disponível, operar com:

### Camada 1 — auditoria por artefato

- arquivos reais;
- checkpoints materiais;
- uploads no Drive;
- links compartilhados.

### Camada 2 — auditoria factual de execução

- registro do que foi tentado;
- registro de limitações do runtime;
- registro do que foi produzido em cada lote.

## Critério de sucesso futuro

A arquitetura estará madura quando o usuário puder abrir o fluxo e ver de forma direta:

- Platao pedindo;
- Sherlock executando;
- Platao corrigindo ou aprovando;
- tudo sem meta-narrativa inventada.

## Definição final

A melhor forma de ver as conversas entre Platao e Sherlock não é simulação.

É infraestrutura real de sessão, visibilidade e streaming.

Sem isso, a única auditoria confiável é por artefato e log factual.