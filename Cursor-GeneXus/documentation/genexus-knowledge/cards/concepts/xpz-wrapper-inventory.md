---
id: xpz-wrapper-inventory
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - wrapper
  - inventory
skills:
  - genexus-xpz-kb-parallel-setup
source_paths:
  - xpz-kb-parallel-setup/SKILL.md
  - scripts/Test-XpzWrapperInventory.ps1
---

# XPZ Wrapper Inventory

Inventory local XPZ wrappers as diagnostic coverage before sync, setup audit or external automation handoff.

## Agent use

- listar wrappers esperados e presentes
- classificar ausente, orfao ou quebrado
- encaminhar correcao local explicitamente

## Guardrails

- inventario e diagnostico e nao corrige wrappers sozinho
- nao deletar nem copiar wrappers sem aprovacao
- nao transformar ausencia em prova de inexistencia da KB

## Traceability

- `xpz-kb-parallel-setup/SKILL.md`
- `scripts/Test-XpzWrapperInventory.ps1`
