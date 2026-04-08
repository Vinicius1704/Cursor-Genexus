---
name: externalproject-erp-analise
description: Use when working on the ExternalProject GeneXus KB or XPZ inside this workspace and you need fast project-specific context before answering.
id: externalproject-erp-analise
titulo: ExternalProject KB Analysis
stack_profile: k2b
skill_type: analysis
kb_scope: externalproject-erp
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md
  - ../../documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../documentacao/analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../documentacao/portal-genexus/v05-casos-guiados/README.md
relacionados:
  - ../genexus-kb-readonly/SKILL.md
  - ../externalproject-erp-kb-adapter/SKILL.md
  - ../genexus-framework-triage/SKILL.md
  - ../genexus-k2b-authoring/SKILL.md
maturidade: audited
tags:
  - externalproject-erp
  - analysis
  - k2b
  - hotspot
---

# ExternalProject KB Analysis

## Purpose

Compress the ExternalProject-specific context that repeatedly matters during analysis, triage, and authoring discussions in this workspace.

## When to use

Use this skill when the KB or XPZ under discussion is ExternalProject and the answer benefits from the known project hotspots, framework slices, or vocabulary already mapped in the workspace.

## Primary references

- `documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md`
- `documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md`
- `documentacao/analises/2026-04-07-externalproject-erp-kb-inspecao.md`
- `documentacao/portal-genexus/v05-casos-guiados/README.md`

## Workflow

1. Start from the portal and the ExternalProject atlas before reopening raw source.
2. Anchor the answer in the known hotspots such as `GenericLoadRoutine`, `K2BFSG.FastStartGAMMenu`, `K2BListAll*`, and `prAPIClienteEmpresaCRUD`.
3. Separate K2B orchestration, WorkWithPlus surfaces, GAM access, and domain objects.
4. Say when the current dossier is enough and when a fresh KB or XPZ check is still needed.

## Guardrails

- Treat ExternalProject as a `k2b` study case even when `WW*` objects appear.
- Do not present stale dossier information as if it were freshly revalidated.
- Keep source material read-only unless the task explicitly moves into XPZ generation.

## Outputs

- Project-specific orientation tied to ExternalProject evidence
- Relevant hotspots, framework slices, and next files to inspect
- Clear confidence statement when the evidence is partial

## Handoff

- Route to `externalproject-erp-kb-adapter` for the compact adapter view.
- Route to `genexus-xpz-dadoscarga` for XPZ mutation around `GenericLoadRoutine`.
- Route to `genexus-k2b-authoring` when the user moves from analysis to implementation guidance.
