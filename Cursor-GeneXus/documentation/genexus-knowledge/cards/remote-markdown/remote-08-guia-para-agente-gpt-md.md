---
id: remote-08-guia-para-agente-gpt-md
card_type: remote_markdown
kb_scope: xpz
confidence: confirmed
topics:
  - agent
  - preflight
  - xpz
  - source
  - validation
  - block-review
  - authoring
  - kb-intelligence
  - metadata
  - gate
skills:
  - genexus-xpz-workflow
  - genexus-xpz-builder
  - genexus-validation-and-gxtest
  - genexus-xpz-reader
  - genexus-xpz-kb-parallel-setup
  - genexus-xpz-index-triage
source_paths:
  - 08-guia-para-agente-gpt.md
---

# Remote Markdown: 08 Guia Para Agente Gpt

Curated traceability card for remote Markdown `08-guia-para-agente-gpt.md` from the GeneXus XPZ skills snapshot.

## Agent use

- rodar preflight
- seguir skills recomendadas
- separar parse XML de Source sanity
- rodar gate consultivo quando houver XML local
- declarar bloco primario
- nomear transicao justificada
- comparar metadados efetivos
- bloquear triagem ampla se indice estiver defasado

## Guardrails

- consultar Knowledge Layer antes de agir
- documentar riscos e validacoes
- XML bem-formado nao prova importacao
- sourceSanityStatus=fail bloqueia empacotamento
- nao reabrir o objeto inteiro por reflexo
- declarar transicao de bloco
- nao inferir frescor por data de arquivo
- drift documental local tambem e pendencia de setup

## Traceability

- `08-guia-para-agente-gpt.md`
