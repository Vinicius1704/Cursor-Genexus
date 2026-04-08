---
name: genexus-wwp-prompts-and-dynamic-forms
description: Use when a WorkWithPlus-based GeneXus task is about prompts, filters, Dynamic Forms, or GAM-linked menu behavior in the WWP stack.
id: genexus-wwp-prompts-and-dynamic-forms
titulo: GeneXus WWP Prompts and Dynamic Forms
stack_profile: wwp
skill_type: authoring
kb_scope: externalproject
frameworks:
  - genexus
  - gam
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/06-dynamic-forms-em-cenario-real.md
  - ../../documentacao/analises/2026-04-08-externalproject-autoria-wwp.md
relacionados:
  - ../genexus-wwp-authoring/SKILL.md
  - ../externalproject-kb-adapter/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - wwp
  - dynamic-forms
  - prompt
  - externalproject
---

# GeneXus WWP Prompts and Dynamic Forms

## Purpose

Handle the WWP-specific layer where prompts, filters, menu wiring, and Dynamic Forms stop being generic screen guidance and become framework-owned behavior.

## When to use

Use this skill when the stack is `wwp` and the request is about prompts, filters, Dynamic Forms, or GAM-linked WWP menu behavior.

## Primary references

- `documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/06-dynamic-forms-em-cenario-real.md`
- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`

## Workflow

1. Confirm the stack is `wwp`.
2. Distinguish business screens from `WWPBaseObjects` and `DynamicForms` infrastructure.
3. Anchor the answer in ExternalProject exemplars such as `WWPBaseObjects.LoadMenu_GAMMenu` and `WorkWithPlus.DynamicForms.*`.
4. State the WWP lab validation path and the confidence level.

## Guardrails

- Do not explain Dynamic Forms using K2B semantics.
- Do not recommend the K2B installation for this work.
- Do not map `GAMWW*` back to K2B menu loaders.

## Outputs

- Prompt or Dynamic Forms recommendation
- WWP object anchors to inspect
- Validation path in the WWP lab

## Handoff

- Route to `externalproject-kb-adapter` for project-specific anchors.
- Route to `genexus-validation-and-gxtest` for the verification path.
