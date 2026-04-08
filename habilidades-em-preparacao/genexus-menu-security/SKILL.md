---
name: genexus-menu-security
description: Use when analyzing GeneXus menus, startup flows, permissions, roles, groups, and GAM-driven visibility in a read-only KB or XPZ.
---

# GeneXus Menu and Security Analysis

Stack target: k2b

Use this skill when the request is about menus, access control, startup wiring, or visible versus hidden functionality.

## Core rule

- Treat the KB and XPZ as read-only inputs.
- Do not modify source objects as part of analysis.
- Build conclusions from existing menu/security artifacts in the workspace.

## Primary sources to inspect together

- Portal central:
  - `documentacao/portal-genexus/README.md`
- Operational security volume:
  - `documentacao/portal-genexus/v05-casos-guiados/README.md`
- K2B track:
  - `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
  - `documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md`
- Foundations and triage volumes:
  - `documentacao/portal-genexus/v01-fundamentos/README.md`
  - `documentacao/portal-genexus/v03-frameworks-e-padroes/README.md`
- `GenericLoadRoutine`
- `K2BFSG.FastStartGAMMenu`
- `K2BListAllStaticMenus`
- `K2BListAllMenusInitializations`
- Related GAM roles, groups, and permission objects

## Workflow

1. Map the menu entry points and startup chain.
2. Identify which objects build the menu and which objects filter visibility.
3. Trace the security source of truth:
   - role permissions
   - group permissions
   - generated menu initialization
   - GAM access flow
4. Compare static menus with dynamic or generated menus.
5. Summarize gaps, mismatches, or missing assignments.

Useful read-only lookups:

```powershell
python utilitarios/search_nav_objects.py "<kb_dir>" --query "FastStartGAMMenu" --json
python utilitarios/search_nav_objects.py "<kb_dir>" --query "Menu" --kind gam --json
```

## What to look for

- Hidden menu items that are still reachable by URL or procedure.
- Permissions that exist in GAM but are not wired into startup data.
- Static menu definitions that do not match generated startup behavior.
- Startup procedures that redefine access rules in addition to the menu structure.

## Decision rules

- Never assume a menu item is hidden only because it is not visible in the UI.
- Always check the menu builder and the security source together.
- If a menu item is present but inaccessible, explain whether the blocker is visibility, permission, or startup wiring.
- If the evidence is incomplete, say which object or export would confirm the result.

## Output expectations

- A short access map
- Relevant menu objects
- Security objects involved
- Any mismatch or risk
- Recommended next verification step

## Companion skills

- Use `genexus-kb-readonly` for the broader read-only KB workflow.
- Use `genexus-framework-triage` to separate K2BTools, WWP, and GAM responsibilities before drawing conclusions.
- For ExternalProject-specific analysis, also use `externalproject-erp-kb-adapter`.
- For authoring requests in this area, prefer `genexus-k2b-menu-and-security`.
