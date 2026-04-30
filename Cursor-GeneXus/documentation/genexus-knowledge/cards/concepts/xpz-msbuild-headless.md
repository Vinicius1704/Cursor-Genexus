---
id: xpz-msbuild-headless
card_type: concept
kb_scope: xpz
confidence: controlled_external
topics:
  - xpz
  - msbuild
  - headless
skills:
  - genexus-xpz-msbuild-import-export
  - genexus-validation-and-gxtest
source_paths:
  - 10-base-operacional-msbuild-headless.md
  - xpz-msbuild-import-export/SKILL.md
---
# XPZ MSBuild Headless

## Summary

Treat MSBuild/headless import and export as external controlled automation: plan locally, require approval, log everything, and never execute from the workspace.

## Agent use

- Recommended skills: genexus-xpz-msbuild-import-export, genexus-validation-and-gxtest
- Topics: xpz, msbuild, headless
- Use this card before acting when the task mentions: MSBuild, headless, importar XPZ, exportar XPZ, probe

## Guardrails

- fluxo externo controlado e auditado
- executar probe antes de importacao
- gerar plano com `xpz_external_automation.py`
- backup externo obrigatorio para KB real

## Agent actions

- sondar ambiente
- preparar parametros explicitos
- confirmar `will_execute: false`
- capturar logs

## Source paths

- `10-base-operacional-msbuild-headless.md`
- `xpz-msbuild-import-export/SKILL.md`
