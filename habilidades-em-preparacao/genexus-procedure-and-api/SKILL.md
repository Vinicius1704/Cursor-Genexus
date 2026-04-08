---
name: genexus-procedure-and-api
description: Use when the GeneXus task is about designing procedures, orchestration flows, service APIs, or integration routines.
id: genexus-procedure-and-api
titulo: GeneXus Procedure and API
stack_profile: generic
skill_type: authoring
kb_scope: generic
frameworks:
  - genexus
fontes_principais:
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/03-procedures-e-apis.md
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/05-apis-rest-e-integracoes.md
relacionados:
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-transaction-and-bc/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - procedure
  - api
  - integration
  - generic
---

# GeneXus Procedure and API

## Purpose

Keep orchestration, business rules, and service contracts separate from UI and pattern-owned surfaces.

## When to use

Use this skill when the object in question is a procedure, integration routine, service API, or orchestration flow.

## Primary references

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/03-procedures-e-apis.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/05-apis-rest-e-integracoes.md`

## Workflow

1. Classify the object as batch, business rule, orchestration, or external API.
2. Keep data contracts separate from UI behavior.
3. Use BCs and SDTs when persistence or structured payloads must be explicit.
4. Anchor the answer in a project exemplar when a real KB is available.

## Guardrails

- Do not confuse a pattern helper procedure with business orchestration.
- Do not tie the API contract to a screen-specific implementation.

## Outputs

- Procedure or API shape recommendation
- Contract and orchestration boundaries
- Validation path for the chosen flow

## Handoff

- Route to `genexus-transaction-and-bc` when persistence semantics become central.
- Route to `genexus-validation-and-gxtest` when the answer needs a verification plan.
