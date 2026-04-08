---
name: genexus-data-provider-and-sdt
description: Use when a GeneXus task is about structured data generation, initial loads, SDTs, or deciding between a Data Provider and a screen-based administration flow.
id: genexus-data-provider-and-sdt
titulo: GeneXus Data Provider and SDT
stack_profile: generic
skill_type: authoring
kb_scope: generic
frameworks:
  - genexus
fontes_principais:
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md
  - ../../documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md
relacionados:
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-screen-authoring/SKILL.md
  - ../genexus-xpz-dadoscarga/SKILL.md
maturidade: operational
tags:
  - data-provider
  - sdt
  - load
  - generic
---

# GeneXus Data Provider and SDT

## Purpose

Clarify when structured data generation belongs in `SDT + Data Provider` instead of a manual screen or pattern-owned surface.

## When to use

Use this skill when the task involves structured outputs, data loads, data contracts, or the line between administration UI and data generation is unclear.

## Primary references

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md`
- `documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md`

## Workflow

1. Decide whether the problem is structure, load, integration, or human interaction.
2. Prefer `SDT + Data Provider` when the output is structured and repeatable.
3. Keep UI concerns separate unless a screen is truly required.
4. Route to `genexus-xpz-dadoscarga` when the real task is `GenericLoadRoutine`.

## Guardrails

- Do not turn a load problem into a UI problem by default.
- Do not assume `GenericLoadRoutine` is a WorkWithPlus feature.

## Outputs

- Recommendation between Data Provider, SDT, and screen flow
- Data-shape rationale
- Next validation or implementation path

## Handoff

- Route to `genexus-screen-authoring` when the user needs a human-operated surface.
- Route to `genexus-xpz-dadoscarga` for XPZ-backed load changes.
