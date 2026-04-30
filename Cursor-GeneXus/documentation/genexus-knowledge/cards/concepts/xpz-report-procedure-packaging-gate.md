---
id: xpz-report-procedure-packaging-gate
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - procedure
  - report
skills:
  - genexus-xpz-builder
  - genexus-validation-and-gxtest
source_paths:
  - 02-regras-operacionais-e-runtime.md
  - 05b-procedure-relatorio-familias-e-templates.md
  - xpz-builder/SKILL.md
---

# XPZ Report Procedure Packaging Gate

Use this card before packaging a report `Procedure`, especially when using a sanitized simple-report mold.

## Agent use

- Load `05b-procedure-relatorio-familias-e-templates.md` before generating from a ready mold.
- Keep `parm(...)` in the `Rules` part and procedural report flow in the `Source` part.
- Put `Output_file(...)`, `Header`, `Footer`, `For each` and `print printBlock...` in `Source`, not in `Rules`.
- Treat `Source <-> layout` coherence as a blocking gate: every printed `printBlock` must exist in layout with coherent `RPT_INTERNAL_NAME`.
- Scan saved `CDATA` Source before packaging and block XML entity spellings such as `&amp;`, `&quot;`, `&gt;` and `&lt;` when literal GeneXus code should remain raw.

## Guardrails

- CDATA Source must preserve literal GeneXus code
- report Source and Rules must not be mixed
- missing PrintBlock or RPT_INTERNAL_NAME coherence blocks packaging
- XML bem-formado nao prova report importavel

## Related

- `xpz-source-sanity-gate`
- `xpz-package-round-collision`
- `xpz-functional-block-review`
