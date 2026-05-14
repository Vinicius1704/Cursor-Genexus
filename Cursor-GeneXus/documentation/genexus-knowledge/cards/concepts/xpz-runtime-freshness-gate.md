---
id: xpz-runtime-freshness-gate
card_type: concept
kb_scope: xpz
confidence: controlled_external
topics:
  - xpz
  - runtime
  - freshness
skills:
  - genexus-xpz-msbuild-build
source_paths:
  - xpz-msbuild-build/SKILL.md
  - scripts/Test-GeneXusRuntimeFreshness.ps1
---

# XPZ Runtime Freshness Gate

Treat runtime freshness as a read-only diagnostic comparing generated artifacts, navigation hints and explicit build logs.

## Agent use

- comparar evidencias explicitas de build e runtime
- marcar lacunas antes de handoff
- bloquear sucesso funcional sem validacao externa

## Guardrails

- runtime freshness e diagnostico; quando depender de GeneXus/MSBuild real, usar apenas `msbuild-run` gated com dry-run padrao
- nao inferir frescor por data solta de arquivo
- frescor de runtime nao prova importacao correta

## Traceability

- `xpz-msbuild-build/SKILL.md`
- `scripts/Test-GeneXusRuntimeFreshness.ps1`
