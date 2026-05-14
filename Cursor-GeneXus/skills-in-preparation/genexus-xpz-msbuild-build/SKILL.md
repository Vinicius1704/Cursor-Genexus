---
name: genexus-xpz-msbuild-build
description: Planejamento auditado de specify/generate/build pos-import via MSBuild GeneXus, com watcher, runtime freshness, KB consistency e gate explicito de reorg.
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

Planejar specify, generate e BuildAll pos-import como handoff externo controlado. Esta skill nao executa GeneXus: ela exige `approval`, usa `utilities/xpz_external_automation.py` como modelo de plano e declara `will_execute: false` ate que uma pessoa leve o plano para um ambiente GeneXus real.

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
3. Monte plano por template seguro: `Invoke-GeneXusKbBuildAll.example.ps1`, `Invoke-GeneXusKbSpecifyGenerate.example.ps1` e `Watch-GeneXusMsBuildLog.example.ps1`.
4. Declare explicitamente se reorg e permitido. Sem aprovacao de reorg, o handoff fica bloqueado.
5. Trate `pmm00xx`, Update Modules, warnings de versao e prompts de consistencia como sinais de log, nao como sucesso funcional.
6. Use `Test-GeneXusKbConsistency.example.ps1` apenas como diagnostico; `Fix` e mutacao de KB exigem aprovacao humana separada.
7. Use `Test-GeneXusRuntimeFreshness.example.ps1` para registrar frescor de artefatos gerados sem inferir runtime completo.
8. Feche o handoff com estado: planejado, bloqueado, executado externamente com logs ou pendente de validacao GeneXus real.

## Guardrails

- Nao executar MSBuild, GeneXus, reorg, specify, generate, build ou watcher real dentro do workspace.
- Nao transformar templates `.example.ps1` em comandos oficiais sem revisao local e aprovacao explicita.
- Nao aceitar `exitCode 0` como prova de sucesso funcional; leia logs, watcher e validacoes externas.
- Nao rodar reorg sem aprovacao explicita e registrada no handoff.
- Nao versionar logs, caminhos privados, XML real ou metadados de KB externa.
- Nao usar build pos-import como substituto de KB Intelligence local; o SQLite segue derivado e regeneravel.

## Outputs

- Plano de build pos-import com `approval`, `will_execute: false`, paths explicitos e logs esperados.
- Lista de gates: reorg, watcher, KB consistency, runtime freshness e validacao externa.
- Handoff para execucao humana em ambiente GeneXus real.

## Handoff

- Para import/export XPZ, use `genexus-xpz-msbuild-import-export`.
- Para diagnosticar erro de compilacao, warning ou teste, use `genexus-validation-and-gxtest`.
- Para voltar ao fluxo XPZ local depois do export ou logs, use `genexus-xpz-sync` e `genexus-xpz-index-triage`.
