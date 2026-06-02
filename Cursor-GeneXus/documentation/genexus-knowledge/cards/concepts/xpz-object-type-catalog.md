---
id: xpz-object-type-catalog
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - kb-intelligence
  - object-type-catalog
  - queryability
skills:
  - genexus-xpz-index-triage
  - genexus-xpz-kb-parallel-setup
source_paths:
  - scripts/README-kb-intelligence.md
  - scripts/gx-object-type-catalog.json
---

# XPZ Effective Object Type Catalog

Load the base GeneXus type catalog with optional parallel KB or explicit overrides before indexing or semantic queries.

## Agent use

- carregar catalogo efetivo
- validar queryability
- rebuildar indice legado

## Guardrails

- schema 1 exige rebuild
- override efetivo nao substitui catalogo base
- bloquear queries semanticas em tipo nao consultavel

## Source paths

- `scripts/README-kb-intelligence.md`
- `scripts/gx-object-type-catalog.json`
