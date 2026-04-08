---
name: genexus-k2b-menu-and-security
description: Use when the request is specifically about menus, startup flows, permissions, GAM, or visibility in a K2BTools-based GeneXus solution.
id: genexus-k2b-menu-and-security
titulo: GeneXus K2B Menu and Security
stack_profile: k2b
skill_type: authoring
kb_scope: externalproject-erp
frameworks:
  - genexus
  - gam
  - k2btools
fontes_principais:
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md
  - ../../documentacao/portal-genexus/v05-casos-guiados/01-menu-permissoes.md
  - ../../documentacao/portal-genexus/v02-atlas-externalproject-erp/02-menu-seguranca-gam.md
relacionados:
  - ../genexus-menu-security/SKILL.md
  - ../externalproject-erp-kb-adapter/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - k2b
  - menu
  - security
  - authoring
---

# GeneXus K2B Menu and Security

## Purpose

Translate menu, startup, GAM, and visibility questions into K2B-specific authoring guidance instead of generic analysis only.

## When to use

Use this skill when the stack is `k2b` and the task is about menu construction, startup objects, permissions, or visibility behavior.

## Primary references

- `documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md`
- `documentacao/portal-genexus/v05-casos-guiados/01-menu-permissoes.md`
- `documentacao/portal-genexus/v02-atlas-externalproject-erp/02-menu-seguranca-gam.md`

## Workflow

1. Confirm the stack is `k2b`.
2. Map startup objects, menu objects, and GAM sources together.
3. Explain visibility, permission, and reachability as different layers.
4. Use ExternalProject exemplars when you need a concrete path.

## Guardrails

- Do not route this guidance through WorkWithPlus menu helpers.
- Do not assume hidden means blocked.
- Keep pattern-owned menu infrastructure separate from business authorization rules.

## Outputs

- K2B menu/security authoring recommendation
- Objects and layers involved
- Validation path for the K2B lab

## Handoff

- Route to `genexus-menu-security` for read-only investigation first when the source of truth is still unclear.
- Route to `genexus-validation-and-gxtest` before claiming the flow is verified.
