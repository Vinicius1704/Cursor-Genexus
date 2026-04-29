---
id: xpz-kb-intelligence-index
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - kb-intelligence
  - index
  - triage
skills:
  - genexus-xpz-index-triage
  - genexus-xpz-kb-parallel-setup
source_paths:
  - xpz-index-triage/SKILL.md
  - 17-kb-intelligence-fase-6-contrato.md
  - 22-kb-intelligence-fase-6-contrato-functional-trace-basic.md
  - 29-kb-intelligence-estudo-update-incremental.md
---
# XPZ KB Intelligence Index

## Summary

Query derived KB Intelligence indexes only after the parallel-folder gate has passed and freshness is understood.

## Agent use

- Recommended skills: genexus-xpz-index-triage, genexus-xpz-kb-parallel-setup
- Topics: kb-intelligence, index, triage
- Use this card before acting when the task mentions: KB Intelligence, indice, functional trace, triagem, consulta

## Guardrails

- ausencia no indice nao prova inexistencia
- nao consultar SQLite fora de gate

## Agent actions

- consultar indice derivado
- decidir rebuild ou sync

## Source paths

- `xpz-index-triage/SKILL.md`
- `17-kb-intelligence-fase-6-contrato.md`
- `22-kb-intelligence-fase-6-contrato-functional-trace-basic.md`
- `29-kb-intelligence-estudo-update-incremental.md`
