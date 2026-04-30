---
id: xpz-package-round-collision
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - packaging
  - import-file
skills:
  - genexus-xpz-builder
source_paths:
  - README.md
  - xpz-builder/SKILL.md
---

# XPZ Package Round Collision

Use this card before writing an `import_file.xml` or another local package with the `NomeCurto_GUID_YYYYMMDD_nn` naming pattern.

## Agent use

- Identify the front prefix as `NomeCurto_GUID_YYYYMMDD`.
- Run a deterministic collision gate before writing, preferably through `Test-*KbPackageCollision.ps1` delegating to `Test-XpzPackageCollision.ps1`.
- Check whether the same prefix and same `nn` already exist before writing.
- Abort on collision instead of overwriting.
- Report the next free `nn` as a suggestion only.
- Do not auto-increment and write automatically with the suggested value.

## Guardrails

- nao sobrescrever rodada existente
- nao autoincrementar em silencio
- nao substituir o gate por raciocinio ad hoc quando o wrapper existir
- manter `PacotesGeradosParaImportacaoNaKbNoGenexus` plano quando esse fluxo existir
- colisao de nome e erro operacional, nao detalhe cosmetico

## Related

- `xpz-source-sanity-gate`
- `xpz-conservative-builder`
- `xpz-history-traceability`
