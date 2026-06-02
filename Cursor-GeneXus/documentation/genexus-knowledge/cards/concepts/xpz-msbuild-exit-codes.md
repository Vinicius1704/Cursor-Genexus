---
id: xpz-msbuild-exit-codes
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - msbuild
  - exit-codes
skills:
  - genexus-xpz-msbuild-build
  - genexus-xpz-msbuild-import-export
source_paths:
  - scripts/msbuild-exit-codes.catalog.json
  - 13-revisao-pre-push.md
---

# XPZ MSBuild Exit Codes Catalog

Classify MSBuild and GeneXus command exits through a curated catalog before deciding retry, abort or external validation.

## Agent use

- classificar exit code
- registrar acao recomendada
- pedir validacao externa quando necessario

## Guardrails

- catalogo classifica sinal, nao executa GeneXus
- falha externa real precisa log e ambiente

## Source paths

- `scripts/msbuild-exit-codes.catalog.json`
- `13-revisao-pre-push.md`
