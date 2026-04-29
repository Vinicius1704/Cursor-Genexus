---
id: xpz-wwp-import-order
card_type: concept
kb_scope: xpz
confidence: controlled_experimental
topics:
  - xpz
  - msbuild
  - workwithplus
skills:
  - genexus-xpz-msbuild-import-export
  - genexus-validation-and-gxtest
source_paths:
  - xpz-msbuild-import-export/SKILL.md
---

# XPZ WorkWithPlus Import Order

Use this card when an XPZ import flow contains WorkWithPlus objects, generated panels or pattern instances.

## Agent use

- Keep base structure and pattern instances in separate import phases.
- Prefer preview/dry-run before any controlled import.
- Import `SEM_WWP` first when the package family is split.
- Import or apply `COM_WWP` only after base conflicts are understood.
- Import custom or instance packages after the base and pattern phase.
- Plan manual cleanup for old generated objects; `import_file` does not remove them automatically.

## Guardrails

- fluxo WorkWithPlus continua experimental e controlado
- nao misturar estrutura base com instancia de pattern no mesmo raciocinio
- build apos cada fase de importacao
- corrigir regressao no menor pacote cirurgico possivel

## Related

- `xpz-msbuild-headless`
- `xpz-package-round-collision`
- `xpz-functional-block-review`
