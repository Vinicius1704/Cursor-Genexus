---
name: genexus-xpz-msbuild-build
description: Planejamento ou execucao gated de specify/generate/build pos-import via MSBuild GeneXus, com dry-run, watcher, runtime freshness, KB consistency, backup e gate explicito de reorg.
id: genexus-xpz-msbuild-build
titulo: GeneXus XPZ MSBuild Build
stack_profile: generic
skill_type: adapter
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/guides/xpz-end-to-end-operational-playbook.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-msbuild-import-export/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: audited
tags:
  - genexus
  - xpz
  - msbuild
  - build
  - external-execution
---

# GeneXus XPZ MSBuild Build

## Purpose

Planejar specify, generate e BuildAll pos-import como fluxo controlado. Esta skill usa `utilities/xpz_external_automation.py msbuild-run` com dry-run padrao (`will_execute: false`) e permite execucao real apenas quando o usuario fornecer `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, `--confirm-post-import-build`, caminhos explicitos, working directory seguro, log JSON, backup confirmado, evidencia de import concluido e gate de reorg quando aplicavel.

## When to use

- Depois de um import XPZ planejado ou executado fora do workspace.
- Quando a tarefa mencionar BuildAll, SpecifyAll, GenerateOnly, watcher, runtime freshness, KB consistency ou reorg.
- Quando logs MSBuild precisam ser separados de validacao funcional real.

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [XPZ End-to-End Operational Playbook](../../documentation/guides/xpz-end-to-end-operational-playbook.md)
- [Templates PowerShell XPZ](../../templates/README.md)
- [Contratos do workspace](../../documentation/guides/plataforma-de-contratos-do-workspace.md)

## Workflow

1. Rode `python utilities/genexus_knowledge.py preflight --task "<tarefa>" --json` e confirme os cards `xpz-msbuild-build`, `xpz-runtime-freshness-gate` e, quando aplicavel, `xpz-kb-consistency-check`.
2. Confirme que importacao, backup externo, KB alvo, logs e responsavel humano foram informados fora do workspace.
3. Monte primeiro o dry-run local: `python utilities/xpz_external_automation.py msbuild-run --operation specify-generate|build-all|consistency|watch-log --kb-path PATH --working-directory PATH --log-path PATH`.
4. Use os templates seguros `Invoke-GeneXusKbBuildAll.example.ps1`, `Invoke-GeneXusKbSpecifyGenerate.example.ps1` e `Watch-GeneXusMsBuildLog.example.ps1` apenas como exemplos revisaveis.
5. Para `build-all` ou `specify-generate` real, faca nova pergunta ao usuario e exija `--confirm-post-import-build`; permissao de import nao autoriza build.
6. Exija evidencia de import concluido por `--after-import-log` com import real `status=completed` ou `--external-import-confirmed`.
7. Declare explicitamente se reorg e permitido. Sem `--allow-reorg --confirm-reorg` e backup confirmado, `build-all` com reorg fica bloqueado.
8. Trate `pmm00xx`, Update Modules, warnings de versao e prompts de consistencia como sinais de log, nao como sucesso funcional.
9. Use `Test-GeneXusKbConsistency.example.ps1` apenas como diagnostico; `--fix` exige `--backup-confirmed` e aprovacao humana separada.
10. Use `Test-GeneXusRuntimeFreshness.example.ps1` para registrar frescor de artefatos gerados sem inferir runtime completo.
11. Feche o handoff com estado: planejado, bloqueado, executado com logs ou pendente de validacao GeneXus real.

## Matriz de decisao de permissao

| Situacao | Resposta da skill | Flags/evidencias |
|----------|-------------------|------------------|
| Plano ou dry-run de build/specify/generate | Emitir `permission_cards` com `id=confirm-post-import-build`, `default_response=deny`, `confirmed=false` e `never_infer_from_context=true` | `will_execute=false` |
| Usuario acabou de autorizar import | Nao buildar; aguardar import concluido e uma nova pergunta | Permissao de import nao e permissao de build |
| Import concluido pelo workspace | Aceitar log em `--after-import-log` se tiver `operation=import`, `will_execute=true` e `status=completed` | Log deve ser explicito e revisavel |
| Import concluido fora do workspace | Aceitar apenas `--external-import-confirmed` como declaracao externa explicita | Registrar risco no handoff |
| BuildAll ou specify-generate real | Exigir `--execute`, token externo, `--confirm-post-import-build`, paths/logs explicitos, backup quando aplicavel e evidencia de import | Bloquear quando faltar evidencia ou permissao separada |

`--confirm-post-import-build` cobre somente a execucao pedida naquela rodada. Reorg, Fix de consistencia e operacoes destrutivas continuam exigindo gates proprios alem da permissao de build.

## Guardrails

- Nao executar MSBuild, GeneXus, reorg, specify, generate, build ou watcher real por default.
- Execucao real exige `msbuild-run --execute`, token, paths explicitos, log JSON, backup quando destrutivo, permissao separada de build e confirmacao de reorg quando houver risco de reorg.
- Nao executar `build-all` ou `specify-generate` real sem `--confirm-post-import-build`.
- Nao aceitar permissao de import automatico como permissao de build.
- Nao executar build pos-import sem evidencia de import concluido ou confirmacao externa explicita.
- Nao transformar templates `.example.ps1` em comandos oficiais sem revisao local e aprovacao explicita.
- Nao aceitar `exitCode 0` como prova de sucesso funcional; leia logs, watcher e validacoes externas.
- Nao rodar reorg sem aprovacao explicita e registrada no handoff.
- Nao versionar logs, caminhos privados, XML real ou metadados de KB externa.
- Nao usar build pos-import como substituto de KB Intelligence local; o SQLite segue derivado e regeneravel.

## Outputs

- Plano ou dry-run de build pos-import com `approval`, `will_execute: false`, paths explicitos e logs esperados.
- Log JSON de execucao real aprovada quando `msbuild-run --execute` for usado.
- Lista de gates: reorg, watcher, KB consistency, runtime freshness e validacao externa.
- Handoff para execucao humana em ambiente GeneXus real.

## Handoff

- Para import/export XPZ, use `genexus-xpz-msbuild-import-export`.
- Para diagnosticar erro de compilacao, warning ou teste, use `genexus-validation-and-gxtest`.
- Para voltar ao fluxo XPZ local depois do export ou logs, use `genexus-xpz-sync` e `genexus-xpz-index-triage`.
