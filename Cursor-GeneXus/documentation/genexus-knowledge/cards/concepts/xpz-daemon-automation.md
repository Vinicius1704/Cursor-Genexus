---
id: xpz-daemon-automation
card_type: concept
kb_scope: xpz
confidence: weak_signal
topics:
  - xpz
  - daemon
  - automation
skills:
  - genexus-xpz-daemon
  - genexus-xpz-sync
  - genexus-xpz-kb-parallel-setup
source_paths:
  - xpz-daemon/SKILL.md
---
# XPZ Daemon Automation

## Summary

Automate XPZ watch or scheduler flows only after the manual flow, gate and rollback path are clear.

## Agent use

- Recommended skills: genexus-xpz-daemon, genexus-xpz-sync, genexus-xpz-kb-parallel-setup
- Topics: xpz, daemon, automation
- Use this card before acting when the task mentions: daemon, Task Scheduler, watch folder, automacao, agendamento

## Guardrails

- nao criar tarefa sem aprovacao explicita
- logs e rollback precisam existir

## Agent actions

- testar fluxo manual
- planejar status stop rollback

## Source paths

- `xpz-daemon/SKILL.md`
