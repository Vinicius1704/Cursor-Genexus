---
name: externalproject-kb-adapter
description: Use when the read-only GeneXus KB under analysis is ExternalProject and you need project-specific orientation for WorkWithPlus, GAM, prompts, Dynamic Forms, or WWP business surfaces.
id: externalproject-kb-adapter
titulo: ExternalProject KB Adapter
stack_profile: wwp
skill_type: adapter
kb_scope: externalproject
frameworks:
  - genexus
  - gam
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md
  - ../../documentacao/analises/2026-04-08-externalproject-autoria-wwp.md
relacionados:
  - ../genexus-kb-readonly/SKILL.md
  - ../genexus-wwp-authoring/SKILL.md
  - ../genexus-wwp-prompts-and-dynamic-forms/SKILL.md
maturidade: operational
tags:
  - externalproject
  - adapter
  - wwp
  - gam
---

# ExternalProject KB Adapter

## Purpose

Act as the shortest path from a generic GeneXus question to the most relevant ExternalProject evidence and WorkWithPlus-specific anchors.

## When to use

Use this skill when the KB is ExternalProject and the answer benefits from concrete WWP exemplars, GAMWW objects, or Dynamic Forms anchors already mapped in the workspace.

## Primary references

- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md`
- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`

## Workflow

1. Confirm the source under discussion is ExternalProject.
2. Start from the ExternalProject anchors such as `PessoaWW`, `SolicitacaoServicoWW`, `WWPBaseObjects.LoadMenu_GAMMenu`, and `GAMWW*`.
3. Route the request into the correct WWP skill once the dominant surface is clear.
4. Keep outputs read-only when the KB is the source.

## Guardrails

- Do not reroute ExternalProject guidance through K2BTools.
- Do not reuse the K2B installation or ExternalProject-specific menu objects.
- Keep the adapter focused on orientation, not full implementation detail.

## Outputs

- ExternalProject-specific starting point
- Relevant WWP anchors and next files to inspect
- Recommended WWP companion skill

## Handoff

- Route to `genexus-wwp-authoring` for general WWP authoring.
- Route to `genexus-wwp-prompts-and-dynamic-forms` for prompts and Dynamic Forms.
