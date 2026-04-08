---
name: externalproject-erp-kb-adapter
description: Use when the read-only GeneXus KB under analysis is ExternalProject and you need a compact adapter that points to the right project-specific evidence and next skills.
id: externalproject-erp-kb-adapter
titulo: ExternalProject KB Adapter
stack_profile: k2b
skill_type: adapter
kb_scope: externalproject-erp
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md
  - ../../documentacao/portal-genexus/v05-casos-guiados/README.md
  - ../../documentacao/portal-genexus/v06-referencias-e-apendices/README.md
  - ../../documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
relacionados:
  - ../genexus-kb-readonly/SKILL.md
  - ../genexus-framework-triage/SKILL.md
  - ../genexus-menu-security/SKILL.md
  - ../externalproject-erp-analise/SKILL.md
maturidade: audited
tags:
  - externalproject-erp
  - adapter
  - kb
  - k2b
---

# ExternalProject KB Adapter

## Purpose

Act as the shortest path from a generic GeneXus question to the most relevant ExternalProject evidence and companion skills.

## When to use

Use this skill when the KB is ExternalProject and you want fast routing to the right dossier, hotspot cluster, or project-specific analysis path.

## Primary references

- `documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md`
- `documentacao/portal-genexus/v05-casos-guiados/README.md`
- `documentacao/portal-genexus/v06-referencias-e-apendices/README.md`
- `documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md`

## Workflow

1. Confirm the source under discussion is ExternalProject.
2. Point to the atlas, dossier, and hotspot objects that best match the request.
3. Route menu and permission questions to the menu/security flow.
4. Route authoring questions to the K2B authoring flow after the project context is anchored.

## Guardrails

- Keep ExternalProject guidance tied to the workspace evidence, not memory.
- Do not route ExternalProject through WorkWithPlus-only recipes.
- Keep the adapter focused on orientation, not full investigation.

## Outputs

- Starting point for ExternalProject-specific analysis
- Hotspot list matched to the request
- Recommended companion skill or utility

## Handoff

- Route to `genexus-menu-security` for visibility, permissions, startup, and GAM.
- Route to `externalproject-erp-analise` for deeper project context.
- Route to `genexus-k2b-authoring` for authoring guidance in the ExternalProject stack.
