---
id: xpz-sync-operational-copy
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - sync
  - xml
skills:
  - genexus-xpz-sync
  - genexus-xpz-kb-parallel-setup
source_paths:
  - xpz-sync/SKILL.md
  - 11-plano-kb-intelligence-incremental.md
---
# XPZ Sync Operational Copy

## Summary

Synchronize exported XPZ into an operational XML area while preserving the original source and traceability.

## Agent use

- Recommended skills: genexus-xpz-sync, genexus-xpz-kb-parallel-setup
- Topics: xpz, sync, xml
- Use this card before acting when the task mentions: sincronizar, sync, XPZ exportado, xml operacional

## Guardrails

- nao editar KB real sem gate
- registrar origem do sync

## Agent actions

- definir origem e destino
- acionar doc ou indice depois do sync

## Source paths

- `xpz-sync/SKILL.md`
- `11-plano-kb-intelligence-incremental.md`
