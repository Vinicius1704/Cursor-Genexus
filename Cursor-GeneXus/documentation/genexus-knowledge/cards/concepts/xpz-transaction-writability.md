---
id: xpz-transaction-writability
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - kb-intelligence
  - transaction
  - writability
skills:
  - genexus-xpz-index-triage
  - genexus-xpz-builder
source_paths:
  - scripts/GeneXusTransactionWritabilityCore.py
  - xpz-builder/responsibilities-by-type/transaction.md
---

# XPZ Transaction Writability

Treat writable attributes as Transaction-derived evidence for package planning and KB Intelligence triage.

## Agent use

- consultar atributos gravaveis
- cruzar atributo com transacoes
- planejar leitura XML adicional

## Guardrails

- gravabilidade e evidencia de triagem, nao prova runtime
- usar fixtures sinteticas nos testes

## Source paths

- `scripts/GeneXusTransactionWritabilityCore.py`
- `xpz-builder/responsibilities-by-type/transaction.md`
