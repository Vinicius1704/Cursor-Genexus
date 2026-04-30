---
id: xpz-metadata-wrapper-contract
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - kb-intelligence
  - metadata
  - wrapper
skills:
  - genexus-xpz-kb-parallel-setup
  - genexus-xpz-index-triage
source_paths:
  - xpz-kb-parallel-setup/SKILL.md
  - scripts/Test-XpzKbMetadataWrapper.ps1
  - xpz-kb-parallel-setup/examples/Get-KbMetadata.example.ps1
---

# XPZ Metadata Wrapper Contract

Use this card when a parallel KB folder exposes metadata through local `Get-*KbMetadata.ps1` and validates it with `Test-*KbMetadataWrapper.ps1`.

## Agent use

- Treat `Test-XpzKbMetadataWrapper.ps1` as the shared contract engine for metadata wrappers.
- Validate that local `Get-*KbMetadata.ps1` exposes `last_xpz_materialization_run_at`, `kb_name` and `source_guid`.
- Accept documented Markdown table fields such as `name` under `Source/Version` and `kb (GUID)` under `Source`.
- If the wrapper returns `(ausente)` for values present in documented metadata, classify the wrapper as stale and align it to the current example.
- Do not edit `kb-source-metadata.md` to hide a wrapper defect.

## Guardrails

- metadata wrapper failure blocks setup closure
- nao tocar metadata real para corrigir wrapper
- nao classificar wrapper como equivalente se campos documentados saem ausentes
- rerun do gate e obrigatorio depois de corrigir wrapper

## Related

- `xpz-metadata-drift-gate`
- `xpz-kb-setup-audit-gate`
- `xpz-parallel-folder-gate`
