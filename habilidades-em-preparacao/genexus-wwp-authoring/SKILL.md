---
name: genexus-wwp-authoring
description: Use when a GeneXus authoring request is explicitly in the WorkWithPlus stack and needs guidance for WWPBaseObjects, work with surfaces, or WorkWithPlus-driven UI.
id: genexus-wwp-authoring
titulo: GeneXus WorkWithPlus Authoring
stack_profile: wwp
skill_type: authoring
kb_scope: externalproject
frameworks:
  - genexus
  - gam
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md
  - ../../documentacao/analises/2026-04-08-externalproject-autoria-wwp.md
  - ../../documentacao/analises/2026-04-08-matriz-confianca-wwp.md
relacionados:
  - ../genexus-stack-selector/SKILL.md
  - ../externalproject-kb-adapter/SKILL.md
  - ../genexus-wwp-prompts-and-dynamic-forms/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - wwp
  - authoring
  - externalproject
  - dynamic-forms
---

# GeneXus WorkWithPlus Authoring

## Purpose

Provide WorkWithPlus-specific authoring guidance while keeping WWP infrastructure, business objects, and validation paths clearly separated.

## When to use

Use this skill when the stack is confirmed as `wwp` and the user needs practical authoring guidance for WorkWithPlus-owned surfaces.

## Primary references

- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`
- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`
- `documentacao/analises/2026-04-08-matriz-confianca-wwp.md`

## Workflow

1. Confirm the stack is `wwp`.
2. Distinguish custom business objects from `WWPBaseObjects` infrastructure.
3. Use ExternalProject exemplars such as `PessoaWW` and `SolicitacaoServicoWW`.
4. Tie the answer to the WWP installation and lab.
5. State the confidence level and validation path.

## Guardrails

- Never mix K2B-specific menu or security objects into a WWP recipe.
- Keep WorkWithPlus-specific guidance out of generic explanations unless the stack is confirmed.
- Never reuse the K2B installation or Aries-based heuristics here.

## Outputs

- WWP-specific authoring recommendation
- Infrastructure versus business boundary
- WWP validation path

## Handoff

- Route to `genexus-wwp-prompts-and-dynamic-forms` when prompts or Dynamic Forms become central.
- Route to `genexus-validation-and-gxtest` before claiming the flow is verified.
