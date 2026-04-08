---
name: genexus-menu-security
description: Use when analyzing GeneXus menus, startup flows, permissions, roles, groups, and GAM-driven visibility in a read-only KB or XPZ.
id: genexus-menu-security
titulo: GeneXus Menu and Security Analysis
stack_profile: k2b
skill_type: analysis
kb_scope: externalproject-erp
frameworks:
  - genexus
  - gam
  - k2btools
fontes_principais:
  - ../../documentacao/portal-genexus/v05-casos-guiados/README.md
  - ../../documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md
  - ../../documentacao/portal-genexus/v02-atlas-externalproject-erp/02-menu-seguranca-gam.md
  - ../../documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
relacionados:
  - ../genexus-kb-readonly/SKILL.md
  - ../genexus-framework-triage/SKILL.md
  - ../externalproject-erp-kb-adapter/SKILL.md
  - ../genexus-k2b-menu-and-security/SKILL.md
maturidade: audited
tags:
  - menu
  - security
  - gam
  - k2b
---

# GeneXus Menu and Security Analysis

## Purpose

Explain startup wiring, menu construction, visibility, and access control without mixing UI reachability with permission truth.

## When to use

Use this skill when the request is about menus, startup, roles, groups, permissions, GAM, or visible versus hidden functionality in the current workspace.

## Primary references

- `documentacao/portal-genexus/v05-casos-guiados/README.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md`
- `documentacao/portal-genexus/v02-atlas-externalproject-erp/02-menu-seguranca-gam.md`
- `documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md`

## Workflow

1. Map the startup chain, menu builders, and GAM sources together.
2. Separate visibility, permission, and reachability as different concerns.
3. Inspect `GenericLoadRoutine`, `K2BFSG.FastStartGAMMenu`, `K2BListAllStaticMenus`, and `K2BListAllMenusInitializations` as one cluster when applicable.
4. Summarize where the real blocker lives: menu wiring, role/group assignment, or startup configuration.

## Guardrails

- Do not assume hidden means blocked.
- Do not explain K2B startup behavior through WorkWithPlus menu helpers.
- Keep the analysis read-only unless the user explicitly asks for XPZ mutation.

## Outputs

- Access map for the affected flow
- Menu and security objects involved
- Mismatch or risk detected
- Recommended next verification step

## Handoff

- Route to `externalproject-erp-kb-adapter` for project-specific context.
- Route to `genexus-k2b-menu-and-security` when the user wants authoring guidance instead of analysis.
- Route to `genexus-xpz-dadoscarga` when permissions must be changed through `GenericLoadRoutine`.
