---
id: xpz-header-structure
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - xml
  - header
skills:
  - genexus-xpz-reader
source_paths:
  - 00-indice-da-base-genexus-xpz-xml.md
  - 01-base-empirica-geral.md
---
# XPZ Header Structure

## Summary

Read KMW, Source, KnowledgeBase, Attributes and Dependencies as evidence, but keep import packages delta-only.

## Agent use

- Recommended skills: genexus-xpz-reader
- Topics: xpz, xml, header
- Use this card before acting when the task mentions: xpz header, majorversion, source block, dependencies, knowledgebase

## Guardrails

- nao inventar GUIDs
- nao afirmar importacao sem evidencia externa
- nao copiar KnowledgeBase, Version, Environment ou Attributes globais para pacote delta

## Agent actions

- identificar blocos estruturais
- separar evidencia confirmada de inferencia
- distinguir metadata de leitura de conteudo importavel

## Source paths

- `00-indice-da-base-genexus-xpz-xml.md`
- `01-base-empirica-geral.md`
