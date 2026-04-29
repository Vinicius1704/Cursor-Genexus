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
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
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
- Ao preparar evidencia para `genexus-xpz-builder`, `genexus-xpz-sync` ou validacao

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)

## Workflow

1. Trate o XPZ como ZIP com XML interno e preserve o arquivo original.
2. Identifique `KMW`, `Source`, `KnowledgeBase`, `Attributes`, `Dependencies`, `Objects` e `ObjectsIdentityMapping` quando existirem.
3. Classifique objetos por tipo, nome, GUID, Part e presenca de Source, Events, Rules, Layout ou Structure.
4. Separe evidencia confirmada de inferencia: GUID presente e confirmado nao e igual a compatibilidade de importacao.
5. Liste riscos como header parcial, Dependencies ausentes, CDATA quebrado, variaveis faltantes ou objetos sem mapeamento.

## Guardrails

- Nao alterar o XPZ durante leitura.
- Nao inferir sucesso de importacao ou build a partir de XML bem formado.
- Nao inventar significado de GUID quando ele nao esta mapeado em `Dependencies`.
- Nao persistir inventarios reais de KB ou de terceiros em areas versionadas.

## Outputs

- Sumario estrutural do pacote
- Lista de objetos, Parts e Dependencies relevantes
- Classificacao de confianca e riscos antes de autoria ou sync

## Handoff

- Para criar ou clonar objeto a partir da leitura, use `genexus-xpz-builder`.
- Para diagnostico de erro de importacao ou build, use `genexus-validation-and-gxtest`.
- Para atualizar documentacao derivada, use `genexus-xpz-doc-builder`.
