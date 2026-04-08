---
name: genexus-transaction-and-bc
description: Use when a GeneXus request is about modeling data, deciding on a Transaction, or using Business Components in procedures, APIs, or loads.
id: genexus-transaction-and-bc
titulo: GeneXus Transaction and BC
stack_profile: generic
skill_type: authoring
kb_scope: generic
frameworks:
  - genexus
fontes_principais:
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/02-transactions-e-bc.md
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md
relacionados:
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-procedure-and-api/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - transaction
  - business-component
  - persistence
  - generic
---

# GeneXus Transaction and BC

## Purpose

Explain how data modeling, `Transaction`, and `Business Component=True` fit together before stack-owned UI patterns enter the picture.

## When to use

Use this skill when the question is about persistence, transactions, BC usage, or the boundary between model and UI.

## Primary references

- `documentacao/portal-genexus/v07-fundamentos-de-autoria/02-transactions-e-bc.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`

## Workflow

1. Explain the role of the `Transaction`.
2. Explain when `Business Component=True` is required.
3. Separate data model, BC usage, and pattern-owned UI.
4. Route to a stack skill only when the surface pattern matters.

## Guardrails

- Do not present generated UI details as BC semantics.
- Keep persistence rules separate from menu and security concerns.

## Outputs

- Transaction and BC recommendation
- Persistence boundary
- Validation path for the chosen pattern

## Handoff

- Route to `genexus-procedure-and-api` when the BC feeds procedures or APIs.
- Route to `genexus-validation-and-gxtest` before claiming the behavior is verified.
