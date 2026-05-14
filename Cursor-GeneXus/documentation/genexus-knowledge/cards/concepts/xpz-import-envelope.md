---
id: xpz-import-envelope
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - import-file
  - package
skills:
  - genexus-xpz-builder
source_paths:
  - scripts/Build-GeneXusImportFileEnvelope.ps1
  - scripts/Test-GeneXusImportFileEnvelope.ps1
---

# XPZ Import Envelope

Build and test import_file.xml envelopes from explicit candidate objects, while keeping write operations previewed and collision-gated.

## Agent use

- planejar envelope em preview
- validar XML e objetos incluidos
- registrar pacote como candidato revisavel

## Guardrails

- envelope de importacao nao prova importacao
- write exige caminho explicito e aprovacao
- rodar SourceSanity e colisao antes de escrever

## Traceability

- `scripts/Build-GeneXusImportFileEnvelope.ps1`
- `scripts/Test-GeneXusImportFileEnvelope.ps1`
