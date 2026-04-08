---
name: genexus-wwp-authoring
description: Use when a GeneXus authoring request is explicitly in the WorkWithPlus stack and needs guidance for WWPBaseObjects, work with surfaces, or WorkWithPlus-driven UI.
---

# GeneXus WorkWithPlus Authoring

Stack target: wwp

## Primary references

- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`
- `documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md`
- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`
- `documentacao/analises/2026-04-08-matriz-confianca-wwp.md`

## Workflow

1. Confirm the stack is `wwp`.
2. Distinguish custom business objects from `WWPBaseObjects` infrastructure.
3. Use `ExternalProject` exemplars such as `PessoaWW` and `SolicitacaoServicoWW`.
4. Tie the answer to the WWP installation and lab.
5. State the confidence level and the WWP validation path.

## Guardrails

- Never mix K2B-specific menu or security objects into a WWP recipe.
- Keep WorkWithPlus-specific guidance out of generic explanations unless the stack is confirmed.
- Never reuse the K2B installation or Aries-based heuristics here.
