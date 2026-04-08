---
name: genexus-data-provider-and-sdt
description: Use when a GeneXus task is about structured data generation, initial loads, SDTs, or deciding between a Data Provider and a screen-based administration flow.
---

# GeneXus Data Provider and SDT

Stack target: generic

## Primary references

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md`
- `documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md`

## Workflow

1. Decide whether the problem is data structure, data load, or human interaction.
2. Prefer `SDT + Data Provider` for structured output and loads.
3. Route to `genexus-xpz-dadoscarga` when the real task is `GenericLoadRoutine`.
4. Route to `wwp` only if Dynamic Forms or WWP prompts are required.

## Guardrails

- Do not turn a load problem into a UI problem by default.
- Do not assume `GenericLoadRoutine` belongs to WorkWithPlus.
