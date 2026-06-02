---
id: xpz-msbuild-build
card_type: concept
kb_scope: xpz
confidence: controlled_external
topics:
  - xpz
  - msbuild
  - build
skills:
  - genexus-xpz-msbuild-build
  - genexus-xpz-msbuild-import-export
  - genexus-validation-and-gxtest
source_paths:
  - xpz-msbuild-build/SKILL.md
  - scripts/Invoke-GeneXusKbBuildAll.ps1
  - scripts/Invoke-GeneXusKbSpecifyGenerate.ps1
  - scripts/Watch-GeneXusMsBuildLog.ps1
---

# XPZ MSBuild Build Handoff

Plan or run post-import specify, generate and build as audited gated automation with dry-run default, watcher logs, explicit build permission, import evidence, backup/reorg gates and runtime evidence.

## Agent use

- gerar plano/dry-run com `will_execute: false`
- executar somente com `msbuild-run --execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`
- exigir `--confirm-post-import-build` e evidencia de import concluido para build/specify/generate real
- separar specify, generate, build e runtime
- registrar handoff e pendencias de GeneXus real

## Guardrails

- reorg exige aprovacao explicita e nao pode ser efeito colateral
- build-all/import exigem backup confirmado antes de execucao real
- permissao de import nao autoriza build pos-import
- build pos-import real exige `--after-import-log` valido ou `--external-import-confirmed`
- consistency com `--fix` exige backup confirmado
- exitCode 0 nao prova sucesso funcional
- capturar watcher e logs antes de declarar build pos-import

## Traceability

- `xpz-msbuild-build/SKILL.md`
- `scripts/Invoke-GeneXusKbBuildAll.ps1`
- `scripts/Invoke-GeneXusKbSpecifyGenerate.ps1`
- `scripts/Watch-GeneXusMsBuildLog.ps1`
