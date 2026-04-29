---
id: xpz-functional-block-review
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - block-review
  - authoring
skills:
  - genexus-xpz-builder
  - genexus-xpz-reader
source_paths:
  - 08-guia-para-agente-gpt.md
  - xpz-builder/SKILL.md
  - xpz-reader/SKILL.md
---

# XPZ Functional Block Review

Use this card before widening an XPZ edit beyond the first affected functional block.

## Agent use

- Declare the `bloco primario` before detailed analysis or XML editing.
- Open a `bloco adjacente` only when there is explicit functional dependency.
- Name each justified block transition in the handoff.
- Stop expanding once the hypothesis is supported.
- State the smallest supported effect scope, including execution context when relevant.

## Block examples

- `WebPanel`: layout, events, variables, serialized functional metadata, identity and container, dependencies.
- `Transaction`: structure, attributes, rules, events, execution context, identity and container.
- `Procedure`: Source, Rules/parm, Variables, calls and dependencies, identity and container, report layout when applicable.
- `DataProvider`: output structure, Source, navigation context, calls and dependencies, identity and container.
- `API`: service contract, events and orchestration, calls and dependencies, data contract, identity and container.

## Guardrails

- nao reabrir o objeto inteiro por reflexo
- nao tratar bloco adjacente como permissao de refatoracao ampla
- declarar transicao de bloco quando ela for necessaria
- concluir no menor escopo sustentado pela evidencia

## Related

- `xpz-source-sanity-gate`
- `xpz-object-families-risk`
- `xpz-structural-diffs`
