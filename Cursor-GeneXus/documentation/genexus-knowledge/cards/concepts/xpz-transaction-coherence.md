---
id: xpz-transaction-coherence
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - transaction
  - coherence
skills:
  - genexus-xpz-builder
  - genexus-xpz-reader
source_paths:
  - 05-transaction-familias-e-templates.md
  - scripts/Test-GeneXusTransactionCoherence.ps1
---

# XPZ Transaction Coherence

Check Transaction Structure, Rules, Events and Business Component coherence before packaging or post-import handoff.

## Agent use

- conferir Structure, Rules e Events em conjunto
- registrar lacunas de Business Component
- bloquear pacote quando a coerencia minima falhar

## Guardrails

- coerencia local nao prova build
- validar XML oficial antes de concluir semantica
- nao misturar familia Transaction com Procedure

## Traceability

- `05-transaction-familias-e-templates.md`
- `scripts/Test-GeneXusTransactionCoherence.ps1`
