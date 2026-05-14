---
id: xpz-ucw-gxcontroltype-reference
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - ucw
  - webpanel
skills:
  - genexus-xpz-builder
  - genexus-xpz-reader
source_paths:
  - 04b-ucw-gxcontroltype-reference.md
---

# XPZ UCW gxControlType Reference

Use the curated UCW gxControlType catalog as a check for FileUpload and related controls, without freezing third-party KB data.

## Agent use

- identificar UCW e gxControlType
- conferir SDT e propriedades de FileUpload
- separar catalogo curado de evidencia do alvo

## Guardrails

- nao usar Event FileUpload1.UploadComplete como padrao generico
- validar FileUploadData e AttCollection=True quando houver FileUpload
- conferir XML oficial antes de fixar controle

## Traceability

- `04b-ucw-gxcontroltype-reference.md`
