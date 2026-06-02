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

Treat MSBuild/headless import and export as controlled automation: plan locally, dry-run by default, require explicit approval token for real execution, and log every run.

## Agent use

- Recommended skills: genexus-xpz-msbuild-import-export, genexus-validation-and-gxtest
- Topics: xpz, msbuild, headless
- Use this card before acting when the task mentions: MSBuild, headless, importar XPZ, exportar XPZ, probe

## Guardrails

- fluxo controlado e auditado
- executar probe/dry-run antes de importacao
- gerar plano ou dry-run com `xpz_external_automation.py`
- execucao real exige `msbuild-run --execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`
- import real exige `--confirm-automatic-import`; contexto ou token generico nao autorizam import automatico
- paths, working directory seguro e log JSON sao obrigatorios
- backup externo obrigatorio para KB real

## Agent actions

- sondar ambiente
- preparar parametros explicitos
- confirmar `will_execute: false` no plano ou dry-run
- confirmar `permission_cards` antes de qualquer execucao real
- registrar bloqueio ou execucao aprovada
- capturar logs

## Source paths

- `10-base-operacional-msbuild-headless.md`
- `xpz-msbuild-import-export/SKILL.md`
