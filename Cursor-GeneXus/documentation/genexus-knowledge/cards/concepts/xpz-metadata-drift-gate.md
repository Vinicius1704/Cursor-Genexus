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
---

# XPZ Metadata Drift Gate

Use this card when a parallel folder declares freshness, status or operational timestamps in local docs or wrappers.

## Agent use

- Compare `kb-source-metadata.md` with `index-metadata` when the wrapper exposes it.
- Treat missing `last_xpz_materialization_run_at` as stale or incompatible.
- Treat a stale or missing index timestamp as a blocker for broad KB Intelligence triage.
- Check whether local `AGENTS.md` or `README.md` freshness notes drift from metadata and gate results.
- Offer regeneration or validation before broad query, generation or package work.

## Guardrails

- nao inferir frescor por data de arquivo
- nao consultar indice amplo se metadados estiverem ausentes ou defasados
- drift documental local tambem e pendencia de setup
- gate bloqueado permite apenas diagnostico minimo da incompatibilidade

## Related

- `xpz-parallel-folder-gate`
- `xpz-kb-intelligence-index`
- `xpz-sync-operational-copy`
