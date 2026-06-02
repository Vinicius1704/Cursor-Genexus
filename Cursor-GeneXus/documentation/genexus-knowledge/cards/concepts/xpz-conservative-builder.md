---
id: xpz-conservative-builder
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - builder
  - authoring
skills:
  - genexus-xpz-builder
  - genexus-authoring-foundations
  - genexus-validation-and-gxtest
source_paths:
  - xpz-builder/SKILL.md
  - 08-guia-para-agente-gpt.md
---
# XPZ Conservative Builder

## Summary

Create or clone XPZ packages as delta-only candidates from target-compatible reference evidence, GUIDs and Parts.

## Agent use

- Recommended skills: genexus-xpz-builder, genexus-authoring-foundations, genexus-validation-and-gxtest
- Topics: xpz, builder, authoring
- Use this card before acting when the task mentions: criar XPZ, clonar XPZ, transaction, GUID, compose xpz

## Guardrails

- nao inventar GUIDs
- usar referencia da mesma KB
- validacao local nao substitui importacao
- nao incluir KnowledgeBase, Version, Environment, Attributes globais ou objetos inalterados no pacote

## Agent actions

- extrair header de referencia
- montar pacote conservador delta-only
- validar diffs

## Source paths

- `xpz-builder/SKILL.md`
- `08-guia-para-agente-gpt.md`
