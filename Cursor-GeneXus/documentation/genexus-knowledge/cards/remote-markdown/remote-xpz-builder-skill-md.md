---
id: remote-xpz-builder-skill-md
card_type: remote_markdown
kb_scope: xpz
confidence: confirmed
topics:
  - xpz
  - builder
  - authoring
  - source
  - validation
  - packaging
  - import-file
  - block-review
  - package
skills:
  - genexus-xpz-builder
  - genexus-authoring-foundations
  - genexus-validation-and-gxtest
  - genexus-xpz-reader
source_paths:
  - xpz-builder/SKILL.md
---

# Remote Markdown: Xpz Builder Skill

Curated traceability card for remote Markdown `xpz-builder/SKILL.md` from the GeneXus XPZ skills snapshot.

## Agent use

- extrair header de referencia
- montar pacote conservador
- separar parse XML de Source sanity
- rodar gate consultivo quando houver XML local
- verificar prefixo e nn antes de escrever
- abortar em colisao
- declarar bloco primario
- nomear transicao justificada
- planejar envelope em preview
- validar XML e objetos incluidos

## Guardrails

- nao inventar GUIDs
- usar referencia da mesma KB
- XML bem-formado nao prova importacao
- sourceSanityStatus=fail bloqueia empacotamento
- nao sobrescrever rodada existente
- nao autoincrementar em silencio
- nao reabrir o objeto inteiro por reflexo
- declarar transicao de bloco
- envelope de importacao nao prova importacao
- write exige caminho explicito e aprovacao

## Traceability

- `xpz-builder/SKILL.md`
