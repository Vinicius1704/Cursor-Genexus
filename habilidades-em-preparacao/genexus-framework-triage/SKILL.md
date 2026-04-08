---
name: genexus-framework-triage
description: Use when you need to classify GeneXus objects, dependencies, or flows as K2BTools, WorkWithPlus, GAM, or custom business logic before answering or routing the request.
id: genexus-framework-triage
titulo: GeneXus Framework Triage
stack_profile: generic
skill_type: triage
kb_scope: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/README.md
  - ../../documentacao/portal-genexus/v03-frameworks-e-padroes/README.md
  - ../../documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md
relacionados:
  - ../genexus-kb-readonly/SKILL.md
  - ../genexus-menu-security/SKILL.md
  - ../genexus-stack-selector/SKILL.md
maturidade: audited
tags:
  - triage
  - framework
  - ownership
  - workspace-contract
---

# GeneXus Framework Triage

## Purpose

Separate framework infrastructure from custom business logic so later guidance stays accurate and routes to the right stack.

## When to use

Use this skill when the main question is "what owns this object or flow?" and the answer depends on distinguishing GeneXus core, GAM, K2BTools, WorkWithPlus, or wrapped custom code.

## Primary references

- `documentacao/portal-genexus/README.md`
- `documentacao/portal-genexus/v03-frameworks-e-padroes/README.md`
- `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`

## Workflow

1. Identify the object family, naming pattern, and nearest related objects.
2. Check whether the object is generated, framework-owned, or business-owned.
3. Classify the result as `framework-owned`, `business-owned`, `framework-wrapped business logic`, or `mixed/uncertain`.
4. Explain the reason in plain language and anchor it in the KB or workspace evidence.
5. If the stack becomes explicit, hand off to the matching stack skill instead of staying generic.

## Guardrails

- Do not classify by name alone when dependencies contradict the name.
- Do not call a business object "framework" only because it lives near generated objects.
- Keep mixed cases tentative and say what extra source would settle the decision.

## Outputs

- Object or flow classification
- Evidence used for the classification
- Why the classification matters for the next step
- The next skill or validation path when the stack is proven

## Handoff

- Route to `genexus-menu-security` when the triage touches menus, roles, groups, startup, or visibility.
- Route to `genexus-k2b-authoring` for confirmed `k2b` authoring guidance.
- Route to `genexus-wwp-authoring` for confirmed `wwp` authoring guidance.
