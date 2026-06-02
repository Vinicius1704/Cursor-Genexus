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

## Permission cards

Planos e dry-runs que mencionam import automatico, import real, BuildAll, specify-generate ou build pos-import devem emitir `permission_cards` com:

- `id`: `confirm-automatic-import` ou `confirm-post-import-build`
- `default_response`: `deny`
- `confirmed`: `false` ate existir resposta afirmativa explicita do usuario
- `required_flag`: `--confirm-automatic-import` para import real ou `--confirm-post-import-build` para build/specify/generate real
- `never_infer_from_context`: `true`
- `prompt_pt`: pergunta direta sobre a acao unica que sera executada

Depois de um import real concluido com `operation=import`, `will_execute=true` e `status=completed`, o payload deve retornar `next_permission_card` com `id=confirm-post-import-build`. Esse card e apenas uma pergunta para a proxima etapa; ele nao executa BuildAll, SpecifyAll, GenerateOnly ou SpecifyAndGenerate.

## Matriz de decisao de permissao

| Situacao | Acao permitida | Bloqueio |
|----------|----------------|----------|
| Plano ou dry-run de import/build | Emitir `permission_cards` com default `deny` e `will_execute=false` | Executar GeneXus/MSBuild |
| `msbuild-run --operation import --execute` | Rodar somente com token externo, backup confirmado e `--confirm-automatic-import` | Usar contexto, historico, intencao inferida ou token generico como permissao |
| Import real concluido | Emitir `next_permission_card` para perguntar se deseja buildar | Encadear build automatico |
| `build-all --execute` ou `specify-generate --execute` | Rodar somente com `--confirm-post-import-build` e evidencia por `--after-import-log` ou `--external-import-confirmed` | Reaproveitar permissao de import |
| Usuario nega ou nao responde | Registrar bloqueio seguro e parar a etapa real | Continuar por contexto |

## Source paths

- `xpz-msbuild-import-export/SKILL.md`
- `xpz-msbuild-build/SKILL.md`
