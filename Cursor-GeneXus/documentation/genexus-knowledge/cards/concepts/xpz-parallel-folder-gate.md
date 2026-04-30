---
id: xpz-parallel-folder-gate
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - gate
  - parallel-folder
skills:
  - genexus-xpz-kb-parallel-setup
source_paths:
  - xpz-kb-parallel-setup/SKILL.md
  - 21-kb-intelligence-fase-6-checklist-operacional-agente.md
---
# XPZ Parallel Folder Gate

## Summary

Prepare a parallel folder and pass a gate before sync, index rebuild, triage or automation touches derived XPZ/XML data.

## Agent use

- Recommended skills: genexus-xpz-kb-parallel-setup
- Topics: xpz, gate, parallel-folder
- Use this card before acting when the task mentions: pasta paralela, gate, Test-KbGate, estrutura

## Guardrails

- nao usar pasta real da KB
- bloquear indice se gate falhar
- bloquear consulta ampla de KB Intelligence ate existir estrutura minima e metadata coerente
- manter XML materializado, SQLite e relatorios reais fora do versionamento

## Agent actions

- validar estrutura minima
- liberar ou bloquear proximas acoes
- confirmar subpastas esperadas, como `ObjetosDaKbEmXml`, `KbIntelligence` e logs locais quando o fluxo exigir
- encaminhar build/query para `genexus_kb_intelligence.py` somente depois do gate
- registrar motivo de bloqueio sem revelar path privado

## Source paths

- `xpz-kb-parallel-setup/SKILL.md`
- `21-kb-intelligence-fase-6-checklist-operacional-agente.md`
