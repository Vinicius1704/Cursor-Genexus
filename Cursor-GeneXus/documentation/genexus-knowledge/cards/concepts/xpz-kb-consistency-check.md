---
id: xpz-kb-consistency-check
card_type: concept
kb_scope: xpz
confidence: controlled_external
topics:
  - xpz
  - kb
  - consistency
skills:
  - genexus-xpz-msbuild-build
  - genexus-validation-and-gxtest
source_paths:
  - xpz-msbuild-build/SKILL.md
  - scripts/Test-GeneXusKbConsistency.ps1
---

# XPZ KB Consistency Check

Plan CheckKnowledgeBase consistency as a diagnostic external gate; any fix mode remains explicit and human-approved.

## Agent use

- planejar consistency check diagnostico
- separar erros reparaveis de bloqueios
- registrar handoff sem executar fix automaticamente

## Guardrails

- modo Fix altera KB e exige aprovacao explicita
- diagnostico nao substitui build nem runtime
- logs externos ficam fora do repositorio

## Traceability

- `xpz-msbuild-build/SKILL.md`
- `scripts/Test-GeneXusKbConsistency.ps1`
