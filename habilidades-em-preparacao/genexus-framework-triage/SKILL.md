---
name: genexus-framework-triage
description: Use when you need to classify GeneXus objects and dependencies as K2BTools, WorkWithPlus, GAM, or custom business logic during read-only KB analysis.
---

# GeneXus Framework Triage

Stack target: generic

Use this skill when the main question is, "What framework owns this object or flow?"

## Purpose

This skill helps separate framework infrastructure from business logic so the analysis stays accurate and focused.

## Triage targets

- K2BTools objects
- WorkWithPlus objects
- GAM objects
- Custom GeneXus objects
- Mixed or wrapped objects that combine framework and business behavior

## Reference source

- Portal central:
  - `documentacao/portal-genexus/README.md`
- Core reference volume:
  - `documentacao/portal-genexus/v03-frameworks-e-padroes/README.md`
- Authoring split:
  - `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`
  - `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
  - `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`
- ExternalProject atlas:
  - `documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md`
- `documentacao/referencias/genexus-k2b-wwp-gam-fontes.md`

## Triage workflow

1. Identify the object type, naming pattern, and surrounding references.
2. Check whether the object is generated, framework-owned, or custom-authored.
3. Look at its dependencies and call chain, not just the object name.
4. Decide whether the object is:
   - framework-owned
   - business-owned
   - framework-wrapped business logic
   - mixed or uncertain
5. Record the reason for the classification in plain language.

## Common signals

- `K2BEntityServices`, `K2BMenu`, `K2BFSG`, and `K2BList*` often point to K2BTools orchestration.
- `WW*`, `ExportWW*`, `ReportWW*`, and `WWPBaseObjects` usually point to WorkWithPlus.
- `GAM` objects, roles, groups, and login/menu security flows usually point to access management.
- Procedures, transactions, and SDTs with business names usually point to domain logic, even if they call framework objects.

## Decision rules

- If the object exists mainly to wire generated behavior, classify it as framework-owned.
- If the object contains business decisions or domain rules, classify it as business-owned.
- If the object is custom but deeply dependent on K2BTools, WWP, or GAM, classify it as business-owned with framework wrapping.
- If the evidence conflicts, keep the classification tentative and say what additional source would settle it.
- If the object proves the stack, hand authoring guidance over to the matching stack skill.

## Best practice

- Do not assume a name is enough.
- Do not label something "framework" just because it lives near generated objects.
- When in doubt, trace the dependency path back to the first custom business object.

## Output format

- Object name
- Classification
- Evidence
- Why it matters
- Next verification step, if needed

## Companion skills

- Use `genexus-kb-readonly` for the broader read-only analysis workflow.
- Use `genexus-menu-security` when the triage touches access or menus.
- Use the portal volumes first when you need project-specific context before classifying the object.
