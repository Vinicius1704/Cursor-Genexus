---
id: xpz-source-sanity-gate
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - source
  - validation
skills:
  - genexus-xpz-builder
  - genexus-validation-and-gxtest
source_paths:
  - 08-guia-para-agente-gpt.md
  - xpz-builder/SKILL.md
  - scripts/Test-GeneXusSourceSanity.ps1
---

# XPZ Source Sanity Gate

Use this card before packaging XML that materially depends on GeneXus `Source`.

## Agent use

- Separate `XML bem-formado` from `Source GeneXus provavelmente importavel`.
- Treat XML parsing as only the first gate.
- Run or adapt a sanitized `Test-GeneXusSourceSanity.ps1` flow when a local XML candidate exists.
- Review structural pairs touched by the delta: `Sub/EndSub`, `For each/EndFor`, `Do Case/EndCase`, and `If/EndIf`.
- Treat `sourceSanityStatus=fail` as a hard stop.
- Treat `sourceSanityStatus=warn` as a conservative review point, never as automatic approval.

## Guardrails

- XML bem-formado nao prova importacao.
- Source sanity nao prova especificacao, build or runtime.
- Do not package while a Source gate failure remains unresolved.
- Prefer rewriting dense or stylistically divergent conditions before packaging.

## Related

- `xpz-functional-block-review`
- `xpz-package-round-collision`
- `xpz-conservative-builder`
