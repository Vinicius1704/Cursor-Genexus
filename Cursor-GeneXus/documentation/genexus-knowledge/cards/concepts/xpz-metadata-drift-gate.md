---
id: xpz-metadata-drift-gate
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - kb-intelligence
  - metadata
  - gate
skills:
  - genexus-xpz-kb-parallel-setup
  - genexus-xpz-index-triage
source_paths:
  - README.md
  - 08-guia-para-agente-gpt.md
  - xpz-kb-parallel-setup/SKILL.md
  - documentation/guides/kb-intelligence-local-playbook.md
---

# XPZ Metadata Drift Gate

Use this card when a parallel folder declares freshness, status or operational timestamps in local docs or wrappers.

## Agent use

- Compare `kb-source-metadata.md` with `index-metadata` when the wrapper exposes it.
- Treat missing `last_xpz_materialization_run_at` as stale or incompatible.
- Treat a stale or missing index timestamp as a blocker for broad KB Intelligence triage.
- Check whether local `AGENTS.md` or `README.md` freshness notes drift from metadata and gate results.
- Offer regeneration or validation before broad query, generation or package work.

## Required comparison

- `last_index_build_run_at` must exist in `index-metadata`.
- `last_xpz_materialization_run_at` must come from explicit source metadata when freshness is required.
- `last_index_build_run_at` must be equal to or later than the declared materialization timestamp.
- `schema_version` must match the local engine contract.
- `input_kind` must match the operational source: `source-root`, `xpz` or `xml`.
- `source_root` or `source_xpz` must be consistent with the current handoff, without committing private paths.

## Guardrails

- nao inferir frescor por data de arquivo
- nao consultar indice amplo se metadados estiverem ausentes ou defasados
- drift documental local tambem e pendencia de setup
- gate bloqueado permite apenas diagnostico minimo da incompatibilidade
- schema ausente ou incompativel exige rebuild, nao leitura manual do SQLite
- ausencia no indice nao prova inexistencia

## Related

- `xpz-parallel-folder-gate`
- `xpz-kb-intelligence-index`
- `xpz-sync-operational-copy`
- `documentation/guides/kb-intelligence-local-playbook.md`
