---
id: xpz-stable-variable-fields
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - metadata
  - sanitization
skills:
  - genexus-xpz-reader
  - genexus-xpz-doc-builder
source_paths:
  - 01c-campos-estaveis-vs-variaveis.md
  - 11-campos-estaveis-vs-variaveis.md
---
# XPZ Stable and Variable Fields

## Summary

Separate reusable structure from volatile metadata such as paths, users, timestamps, GUIDs and environment data.

## Agent use

- Recommended skills: genexus-xpz-reader, genexus-xpz-doc-builder
- Topics: xpz, metadata, sanitization
- Use this card before acting when the task mentions: campos estaveis, campos variaveis, metadata, sanitizar

## Guardrails

- nao versionar paths privados
- nao promover metadata volatil a template

## Agent actions

- classificar campos antes de documentar
- remover identificadores sensiveis

## Source paths

- `01c-campos-estaveis-vs-variaveis.md`
- `11-campos-estaveis-vs-variaveis.md`
