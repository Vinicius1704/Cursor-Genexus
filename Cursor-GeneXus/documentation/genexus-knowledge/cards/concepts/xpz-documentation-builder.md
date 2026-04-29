---
id: xpz-documentation-builder
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - documentation
  - sanitization
skills:
  - genexus-xpz-doc-builder
source_paths:
  - xpz-doc-builder/SKILL.md
  - 09-inventario-e-rastreabilidade-publica.md
---
# XPZ Documentation Builder

## Summary

Generate human documentation from sanitized XPZ/XML evidence without committing raw inventories or third-party KB memory.

## Agent use

- Recommended skills: genexus-xpz-doc-builder
- Topics: xpz, documentation, sanitization
- Use this card before acting when the task mentions: documentacao, markdown, inventario, sanitizado

## Guardrails

- nao versionar inventario bruto
- separar evidencia de inferencia

## Agent actions

- gerar resumo sanitizado
- registrar limites de confianca

## Source paths

- `xpz-doc-builder/SKILL.md`
- `09-inventario-e-rastreabilidade-publica.md`
