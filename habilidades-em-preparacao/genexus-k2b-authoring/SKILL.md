---
name: genexus-k2b-authoring
description: Use when a GeneXus authoring request is explicitly in the K2BTools stack and needs K2B-specific guidance for patterns, generated surfaces, or safe extension points.
---

# GeneXus K2B Authoring

Stack target: k2b

## Primary references

- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
- `documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md`
- `documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md`
- `documentacao/analises/2026-04-08-externalproject-erp-autoria-k2b.md`
- `documentacao/analises/2026-04-08-matriz-confianca-k2b.md`

## Workflow

1. Confirm the stack is `k2b`.
2. Anchor the answer in `ExternalProject` when a concrete example helps.
3. Separate transaction/model decisions from pattern-owned UI and generated infrastructure.
4. Call out what is safe to extend versus what is generated.
5. State the confidence level and the K2B validation path.

## Guardrails

- Never recommend using the WWP installation.
- Never treat `K2BFSG` or `K2BListAll*` as generic GeneXus objects.
- Never reuse a WorkWithPlus recipe in this stack.
