---
id: xpz-explicit-import-build-permission
card_type: concept
kb_scope: xpz
confidence: confirmed
topics:
  - xpz
  - permission
  - msbuild
skills:
  - genexus-xpz-msbuild-import-export
  - genexus-xpz-msbuild-build
source_paths:
  - xpz-msbuild-import-export/SKILL.md
  - xpz-msbuild-build/SKILL.md
---
# XPZ Explicit Import Build Permission

## Summary

Require two separate user permissions for real XPZ automation: one for automatic import and another for post-import build after a completed import.

## Agent use

- Recommended skills: genexus-xpz-msbuild-import-export, genexus-xpz-msbuild-build
- Topics: xpz, permission, msbuild
- Use this card before acting when the task mentions: import automatico, buildar, pos-import, BuildAll, specify-generate, execucao real, confirm-automatic-import, confirm-post-import-build

## Guardrails

- permissao de import automatico deve ser perguntada explicitamente antes de import real
- permissao de import nao autoriza build
- build pos-import exige nova pergunta explicita depois de import concluido
- contexto, historico da conversa ou token generico nao contam como autorizacao
- build pos-import real exige evidencia de import concluido ou confirmacao externa explicita

## Agent actions

- perguntar se o usuario autoriza import automatico antes de executar import real
- depois de import concluido, perguntar se deseja buildar
- registrar permissao negada como bloqueio seguro
- exigir `--confirm-automatic-import` para import real
- exigir `--confirm-post-import-build` e evidencia de import para build pos-import real

## Source paths

- `xpz-msbuild-import-export/SKILL.md`
- `xpz-msbuild-build/SKILL.md`
