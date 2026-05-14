---
id: remote-02-regras-operacionais-e-runtime-md
card_type: remote_markdown
kb_scope: xpz
confidence: confirmed
topics:
  - xpz
  - runtime
  - freshness
  - source
  - validation
skills:
  - genexus-xpz-msbuild-build
  - genexus-xpz-builder
  - genexus-validation-and-gxtest
source_paths:
  - 02-regras-operacionais-e-runtime.md
---

# Remote Markdown: 02 Regras Operacionais E Runtime

Curated traceability card for remote Markdown `02-regras-operacionais-e-runtime.md` from the GeneXus XPZ skills snapshot.

## Agent use

- comparar evidencias explicitas de build e runtime
- marcar lacunas antes de handoff
- separar parse XML de Source sanity
- rodar gate consultivo quando houver XML local

## Guardrails

- runtime freshness e diagnostico; GeneXus/MSBuild real so por msbuild-run gated
- nao inferir frescor por data solta de arquivo
- XML bem-formado nao prova importacao
- sourceSanityStatus=fail bloqueia empacotamento

## Traceability

- `02-regras-operacionais-e-runtime.md`
