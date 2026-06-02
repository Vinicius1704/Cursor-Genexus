---
name: genexus-xpz-reader
description: Leitura estrutural e diagnostico de XPZ/XML GeneXus sem prometer importacao, build ou comportamento runtime.
id: genexus-xpz-reader
titulo: GeneXus XPZ Reader
stack_profile: generic
skill_type: analysis
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/guides/xpz-end-to-end-operational-playbook.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: audited
tags:
  - genexus
  - xpz
  - reader
  - xml
  - analysis
---

# GeneXus XPZ Reader

## Purpose

Ler XPZ ou XML exportado pelo GeneXus de forma estrutural, extraindo familias de objetos, Parts, variaveis, Sources, Dependencies e sinais de risco sem transformar leitura em promessa de importacao.

## When to use

- Ao receber um XPZ para entender conteudo, escopo e riscos
- Ao comparar objetos, Parts ou Dependencies antes de qualquer autoria
- Ao identificar WorkWithForWeb CDATA, UCW `gxControlType`, FileUpload ou Transaction coherence antes de editar
- Ao preparar evidencia para `genexus-xpz-builder`, `genexus-xpz-sync` ou validacao

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)

## Workflow

1. Trate o XPZ como ZIP com XML interno e preserve o arquivo original.
2. Identifique `KMW`, `Source`, `KnowledgeBase`, `Attributes`, `Dependencies`, `Objects` e `ObjectsIdentityMapping` quando existirem.
3. Classifique objetos por tipo, nome, GUID, Part e presenca de Source, Events, Rules, Layout ou Structure.
4. Declare o bloco primario da analise quando o objeto for WebPanel, Transaction, Procedure, DataProvider ou API.
5. Abra bloco adjacente apenas por dependencia funcional explicita e nomeie a transicao no handoff.
6. Para WorkWithForWeb, mapeie a hierarquia de `CDATA` e a ancora exata antes de recomendar alteracao.
7. Para UCW, catalogue `gxControlType`, SDT e propriedades confirmadas, sem extrapolar de outro controle.
8. Para Transaction, leia `Structure`, `Rules`, `Events` e Business Component como conjunto de coerencia.
9. Separe evidencia confirmada de inferencia: GUID presente e confirmado nao e igual a compatibilidade de importacao.
10. Quando a leitura preparar um pacote de importacao, classifique `KnowledgeBase`, `Source/Version`, `Source/Environment` e `Attributes` globais como metadata de contexto, nao como conteudo a copiar para o delta.
11. Liste riscos como pacote amplo demais, header parcial, Dependencies ausentes, CDATA quebrado ou escapado indevidamente, variaveis faltantes, Source com gate pendente ou objetos sem mapeamento.

## Guardrails

- Nao alterar o XPZ durante leitura.
- Nao inferir sucesso de importacao ou build a partir de XML bem formado.
- Nao inventar significado de GUID quando ele nao esta mapeado em `Dependencies`.
- Nao persistir inventarios reais de KB ou de terceiros em areas versionadas.
- Nao recomendar copia de `KnowledgeBase`, `Version`, `Environment` ou `Attributes` globais para pacote delta-only.
- Nao transformar warning de SourceSanity em aprovacao automatica.
- Nao tratar `CDATA` com entidades XML escapadas como Source literal valido quando o conteudo deveria permanecer codigo GeneXus cru.
- Nao concluir em escopo maior que o bloco funcional sustentado pela evidencia.
- Nao tratar ausencia no indice ou no catalogo local como prova de inexistencia no XML oficial.

## Outputs

- Sumario estrutural do pacote
- Lista de objetos, Parts e Dependencies relevantes
- Classificacao de confianca e riscos antes de autoria ou sync

## Handoff

- Para criar ou clonar objeto a partir da leitura, use `genexus-xpz-builder`.
- Para diagnostico de erro de importacao ou build, use `genexus-validation-and-gxtest`.
- Para atualizar documentacao derivada, use `genexus-xpz-doc-builder`.
