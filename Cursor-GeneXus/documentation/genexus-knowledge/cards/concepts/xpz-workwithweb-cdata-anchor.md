---
id: xpz-workwithweb-cdata-anchor
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - xpz
  - workwithweb
  - cdata
skills:
  - genexus-xpz-builder
  - genexus-xpz-reader
source_paths:
  - 01j-workwithweb-cdata-padroes.md
---

# XPZ WorkWithWeb CDATA Anchor

Anchor WorkWithForWeb CDATA edits by structural tabs and selection blocks before touching actions or grid-specific XML.

## Agent use

- localizar a hierarquia CDATA antes da edicao
- escolher ancora estrutural minima
- preservar CDATA literal e revisar escopo do bloco

## Guardrails

- nao usar regex generica sobre <actions>
- ancorar CDATA por selection, tab code ou grid especifico
- validar XML real antes de inserir evento

## Traceability

- `01j-workwithweb-cdata-padroes.md`
