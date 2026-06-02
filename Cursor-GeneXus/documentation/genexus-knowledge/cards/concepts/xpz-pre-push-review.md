---
id: xpz-pre-push-review
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - pre-push
  - powershell
skills:
  - genexus-xpz-workflow
  - genexus-xpz-msbuild-build
source_paths:
  - 13-revisao-pre-push.md
  - scripts/Invoke-PrePushMechanicalChecks.ps1
---

# XPZ Pre Push Review

Run PowerShell 7.4+ mechanical checks and a semantic pre-push review before publishing XPZ platform changes.

## Agent use

- validar runtime PowerShell
- rodar checks mecanicos
- emitir veredicto semantico

## Guardrails

- pwsh 7.4 ou superior
- separar checks mecanicos de veredicto semantico
- nao autoeditar por relatorio bruto

## Source paths

- `13-revisao-pre-push.md`
- `scripts/Invoke-PrePushMechanicalChecks.ps1`
