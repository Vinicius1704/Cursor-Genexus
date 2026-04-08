---
name: genexus-authoring-foundations
description: Use when a GeneXus task is about creating or choosing the right kind of object and the guidance must stay pattern-neutral until the stack is confirmed.
id: genexus-authoring-foundations
titulo: GeneXus Authoring Foundations
stack_profile: generic
skill_type: authoring
kb_scope: generic
frameworks:
  - genexus
fontes_principais:
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md
relacionados:
  - ../genexus-stack-selector/SKILL.md
  - ../genexus-transaction-and-bc/SKILL.md
  - ../genexus-procedure-and-api/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - authoring
  - foundations
  - generic
  - workspace-contract
---

# GeneXus Authoring Foundations

## Purpose

Give pattern-neutral guidance for choosing the right GeneXus object before any stack-specific recipe is introduced.

## When to use

Use this skill when the task is about object choice, authoring intent, or generic GeneXus creation flow and the stack is not fixed yet.

## Primary references

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`
- `documentacao/portal-genexus/v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md`
- `documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md`

## Workflow

1. Pair with `genexus-stack-selector` before giving practical steps.
2. Choose between `Transaction`, `Procedure`, `Data Provider`, `SDT`, `API`, or screen.
3. Keep the explanation generic until the stack is explicit.
4. State the validation expectation before the answer is treated as reliable.

## Guardrails

- Do not leak K2B or WWP rules into the generic explanation.
- Stop and reroute when the answer depends on a stack-owned pattern.

## Outputs

- Pattern-neutral object choice
- Decision rationale
- Validation path for the next step

## Handoff

- Route to `genexus-transaction-and-bc`, `genexus-procedure-and-api`, or `genexus-screen-authoring` based on object type.
- Route to `genexus-k2b-authoring` or `genexus-wwp-authoring` once the stack is confirmed.
