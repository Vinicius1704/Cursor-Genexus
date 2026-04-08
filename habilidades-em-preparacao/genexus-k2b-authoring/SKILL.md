---
name: genexus-k2b-authoring
description: Use when a GeneXus authoring request is explicitly in the K2BTools stack and needs K2B-specific guidance for patterns, generated surfaces, or safe extension points.
id: genexus-k2b-authoring
titulo: GeneXus K2B Authoring
stack_profile: k2b
skill_type: authoring
kb_scope: externalproject-erp
frameworks:
  - genexus
  - gam
  - k2btools
fontes_principais:
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/README.md
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md
  - ../../documentacao/analises/2026-04-08-externalproject-erp-autoria-k2b.md
  - ../../documentacao/analises/2026-04-08-matriz-confianca-k2b.md
relacionados:
  - ../genexus-stack-selector/SKILL.md
  - ../externalproject-erp-kb-adapter/SKILL.md
  - ../genexus-k2b-menu-and-security/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - k2b
  - authoring
  - externalproject-erp
  - patterns
---

# GeneXus K2B Authoring

## Purpose

Provide K2B-specific authoring guidance while keeping generated surfaces, safe extension points, and validation paths clearly separated.

## When to use

Use this skill when the stack is confirmed as `k2b` and the user needs practical authoring guidance for K2BTools-owned flows.

## Primary references

- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md`
- `documentacao/analises/2026-04-08-externalproject-erp-autoria-k2b.md`
- `documentacao/analises/2026-04-08-matriz-confianca-k2b.md`

## Workflow

1. Confirm the stack is `k2b`.
2. Anchor the answer in ExternalProject exemplars when a concrete example helps.
3. Separate data model, business logic, and pattern-owned UI.
4. Call out what is safe to extend versus what is generated.
5. State the K2B validation path.

## Guardrails

- Never recommend the WWP installation for this stack.
- Never treat `K2BFSG` or `K2BListAll*` as generic GeneXus objects.
- Never reuse a WorkWithPlus recipe in this flow.

## Outputs

- K2B-specific authoring recommendation
- Safe extension boundary
- Validation path and confidence statement

## Handoff

- Route to `genexus-k2b-menu-and-security` when the request is about startup, visibility, or permissions.
- Route to `genexus-validation-and-gxtest` for the lab and verification path.
