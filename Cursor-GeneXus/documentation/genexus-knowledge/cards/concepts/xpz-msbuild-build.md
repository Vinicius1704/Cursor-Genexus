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

Plan post-import specify, generate and build as an audited external handoff with watcher logs, explicit reorg gate and runtime evidence.

## Agent use

- gerar plano externo com will_execute false
- separar specify, generate, build e runtime
- registrar handoff e pendencias de GeneXus real

## Guardrails

- reorg exige aprovacao explicita e nao pode ser efeito colateral
- exitCode 0 nao prova sucesso funcional
- capturar watcher e logs antes de declarar build pos-import

## Traceability

- `xpz-msbuild-build/SKILL.md`
- `scripts/Invoke-GeneXusKbBuildAll.ps1`
- `scripts/Invoke-GeneXusKbSpecifyGenerate.ps1`
- `scripts/Watch-GeneXusMsBuildLog.ps1`
