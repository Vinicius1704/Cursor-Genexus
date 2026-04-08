---
name: genexus-stack-selector
description: Use when a GeneXus authoring request needs an explicit choice between generic GeneXus, K2BTools, or WorkWithPlus before any practical guidance is given.
id: genexus-stack-selector
titulo: GeneXus Stack Selector
stack_profile: generic
skill_type: orchestration
kb_scope: generic
frameworks:
  - genexus
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/README.md
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/README.md
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md
  - ../../utilitarios/catalogar_objetos_autoria.py
relacionados:
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-k2b-authoring/SKILL.md
  - ../genexus-wwp-authoring/SKILL.md
  - ../externalproject-kb-adapter/SKILL.md
  - ../externalproject-erp-kb-adapter/SKILL.md
maturidade: audited
tags:
  - stack
  - selector
  - orchestration
  - routing
---

# GeneXus Stack Selector

## Purpose

Force an explicit stack decision before authoring guidance starts so generic, K2B, and WWP rules do not leak into each other.

## When to use

Use this skill whenever a GeneXus authoring request has not yet been locked to `generic`, `k2b`, or `wwp`.

## Primary references

- `documentacao/portal-genexus/README.md`
- `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
- `utilitarios/catalogar_objetos_autoria.py`

## Workflow

1. Confirm whether the request is `generic`, `k2b`, or `wwp`.
2. If a KB is available, use `catalogar_objetos_autoria.py` to confirm the stack signals.
3. Reject mixed-stack guidance and reroute if the requested stack conflicts with the KB.
4. Read the matching portal volume before offering practical steps.

## Guardrails

- Pick one stack before giving any recipe.
- Route `ExternalProject` to `k2b` and `ExternalProject` to `wwp`.
- Refuse mixed-stack guidance.

## Outputs

- Selected stack
- Matching KB and lab
- What must not be mixed with that stack

## Handoff

- Route to `genexus-authoring-foundations` for generic authoring.
- Route to `genexus-k2b-authoring` for K2B.
- Route to `genexus-wwp-authoring` for WWP.
