---
name: genexus-k2b-menu-and-security
description: Use when the request is specifically about menus, startup flows, permissions, GAM, or visibility in a K2BTools-based GeneXus solution.
---

# GeneXus K2B Menu and Security

Stack target: k2b

## Primary references

- `documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md`
- `documentacao/portal-genexus/v05-casos-guiados/01-menu-permissoes.md`
- `documentacao/portal-genexus/v02-atlas-externalproject-erp/02-menu-seguranca-gam.md`

## Workflow

1. Confirm the stack is `k2b`.
2. Map startup objects, menu objects, and GAM sources together.
3. Explain visibility, permission, and reachability as separate concerns.
4. Use `ExternalProject` exemplars when available.

## Guardrails

- Do not route this analysis through WorkWithPlus menu helpers.
- Do not assume hidden means blocked.
