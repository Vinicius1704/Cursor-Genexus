---
name: genexus-screen-authoring
description: Use when the request is about GeneXus screens, web panels, work with surfaces, prompts, or deciding between a custom screen and a pattern-owned UI.
id: genexus-screen-authoring
titulo: GeneXus Screen Authoring
stack_profile: generic
skill_type: authoring
kb_scope: generic
frameworks:
  - genexus
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/README.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md
relacionados:
  - ../genexus-stack-selector/SKILL.md
  - ../genexus-k2b-authoring/SKILL.md
  - ../genexus-wwp-authoring/SKILL.md
maturidade: operational
tags:
  - screen
  - web-panel
  - ui
  - generic
---

# GeneXus Screen Authoring

## Purpose

Clarify whether a requested surface should stay a generic GeneXus screen or be routed into a stack-owned pattern surface.

## When to use

Use this skill when the request is about screens, prompts, web panels, work with surfaces, or the tradeoff between custom UI and pattern-owned UI.

## Primary references

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`

## Workflow

1. Decide whether the surface is custom, K2B-owned, or WWP-owned.
2. Keep the generic explanation limited to GeneXus screen semantics.
3. Route to the stack-specific skill as soon as the owning pattern is known.
4. State what part of the screen is custom versus generated.

## Guardrails

- Never mix K2B and WWP screen patterns in the same answer.
- Do not stay generic longer than needed once the stack is proven.

## Outputs

- Screen ownership recommendation
- Safe customization boundary
- Next stack-specific handoff when needed

## Handoff

- Route to `genexus-k2b-authoring` for K2B surfaces.
- Route to `genexus-wwp-authoring` or `genexus-wwp-prompts-and-dynamic-forms` for WWP surfaces.
