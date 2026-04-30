---
id: xpz-kb-setup-audit-gate
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - kb-intelligence
  - setup
  - audit
skills:
  - genexus-xpz-kb-parallel-setup
source_paths:
  - xpz-kb-parallel-setup/SKILL.md
  - scripts/Test-XpzSetupAudit.ps1
  - xpz-kb-parallel-setup/examples/Test-KbSetupAudit.example.ps1
---

# XPZ KB Setup Audit Gate

Use this card when the task is to audit an existing parallel folder instead of recreating or blindly updating it.

## Agent use

- Classify the operational intent first: `auditar_setup`, `corrigir_wrapper_local` or `atualizar_bootstrap_local`.
- Prefer `Test-XpzSetupAudit.ps1` through a local `Test-*KbSetupAudit.ps1` wrapper for a short consolidated handoff.
- Keep `Test-*KbGate.ps1`, `Test-*KbMetadataWrapper.ps1`, SourceSanity and package-collision wrappers as primary evidence.
- Report `sync/materializacao`, `indice/gate`, `metadata wrapper`, `empacotamento local` and `estado_operacional_sugerido`.
- If the audit finds a deterministic stale wrapper, switch explicitly from audit to wrapper correction and rerun the affected gate.

## Guardrails

- setup audit nao substitui gates especificos
- nao recriar pasta com historico real
- nao declarar tudo certo se AGENTS.md ou README.md estiverem defasados
- handoff deve separar diagnostico de correcao

## Related

- `xpz-metadata-wrapper-contract`
- `xpz-metadata-drift-gate`
- `xpz-parallel-folder-gate`
