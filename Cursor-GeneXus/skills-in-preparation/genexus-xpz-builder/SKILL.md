---
name: genexus-xpz-builder
description: Criacao, clonagem e empacotamento conservador de XPZ GeneXus usando referencia real da mesma KB.
id: genexus-xpz-builder
titulo: GeneXus XPZ Builder
stack_profile: generic
skill_type: authoring
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-reader/SKILL.md
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - genexus
  - xpz
  - builder
  - authoring
  - packaging
---

# GeneXus XPZ Builder

## Purpose

Gerar, clonar ou modificar XPZ de forma conservadora, reaproveitando header, GUIDs e Dependencies extraidos de uma referencia valida da mesma KB e deixando claro o que foi validado localmente.

## When to use

- Ao criar um XPZ novo a partir de um XPZ de referencia
- Ao substituir Source, Events, Rules, Layout ou Structure de um objeto conhecido
- Ao empacotar templates XML do workspace para uma importacao manual posterior

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates GeneXus](../../templates/README.md)

## Workflow

1. Use `genexus-xpz-reader` para levantar header, Dependencies, Parts e objetos de referencia.
2. Extraia os blocos estruturais da mesma KB de destino: `KMW`, `Source`, `KnowledgeBase`, `Attributes` e `Dependencies`.
3. Escolha template ou objeto base compativel com a familia a ser criada.
4. Declare variaveis usadas no Source e preserve CDATA.
5. Monte o pacote com utilitarios locais como `compose_xpz.py` e valide diferencas com `genexus_platform.py validate`.
6. Documente o que foi validado: XML, estrutura, diffs e riscos remanescentes.

## Guardrails

- Nunca inventar GUIDs de KB, versao, objeto, tipo de objeto ou Part.
- Nunca chamar um XPZ de "pronto para producao" sem importacao e build reais fora do workspace.
- Nao misturar templates sanitizados com dados reais de KB em area versionada.
- Nao substituir o papel da revisao GeneXus: este fluxo prepara pacote, nao garante runtime.

## Outputs

- XPZ derivado ou XML pronto para empacotamento
- Relatorio de diferenca antes/depois
- Lista de validacoes locais e validacoes externas pendentes

## Handoff

- Para validar sintaxe GeneXus, use `genexus-authoring-foundations`.
- Para erro de compilacao ou importacao, use `genexus-validation-and-gxtest`.
- Para sincronizar XML exportado de volta ao arquivo oficial, use `genexus-xpz-sync`.
