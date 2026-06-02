---
id: xpz-kb-intelligence-index
card_type: concept
kb_scope: xpz
confidence: strong_signal
topics:
  - kb-intelligence
  - index
  - triage
skills:
  - genexus-xpz-index-triage
  - genexus-xpz-kb-parallel-setup
source_paths:
  - xpz-index-triage/SKILL.md
  - 17-kb-intelligence-fase-6-contrato.md
  - 22-kb-intelligence-fase-6-contrato-functional-trace-basic.md
  - 29-kb-intelligence-estudo-update-incremental.md
  - documentation/guides/kb-intelligence-local-playbook.md
---
# XPZ KB Intelligence Index

## Summary

Build, query and validate derived KB Intelligence indexes only after the parallel-folder gate has passed and freshness is understood.

## Agent use

- Recommended skills: genexus-xpz-index-triage, genexus-xpz-kb-parallel-setup
- Topics: kb-intelligence, index, triage
- Use this card before acting when the task mentions: KB Intelligence, indice, functional trace, triagem, consulta

## Guardrails

- ausencia no indice nao prova inexistencia
- nao consultar SQLite fora de gate
- nao inferir frescor por data de arquivo
- tratar schema_version ausente, schema 1 ou versao incompativel como rebuild obrigatorio
- respeitar `queryableByKbIntelligence=false` como bloqueio semantico com exit `11`
- tratar XML/XPZ como fonte normativa e SQLite como derivado regeneravel
- versionar apenas fixtures e casos sinteticos

## Local contract

- Engine: `utilities/genexus_kb_intelligence.py`
- Normative guide: `documentation/guides/kb-intelligence-local-playbook.md`
- Inputs: `source-root`, `xpz`, `xml` or explicit `auto`
- Tables: `metadata`, `objects`, `evidence`, `relations`
- Schema gate: `schema_version = 2`
- Catalog: `documentation/references/gx-object-type-catalog.json`, override por `--parallel-kb-root` ou `--catalog-override-path`
- Freshness fields: `last_index_build_run_at` and explicit `last_xpz_materialization_run_at`
- Core queries: `index-metadata`, `search-objects`, `list-by-type`, `attribute-info`, `transaction-writable-attributes`, `object-info`, `who-uses`, `what-uses`, `show-evidence`, `impact-basic`, `functional-trace-basic`
- Advanced extraction: Source calls, For each table reads, Business Component load hints, Transaction/Table/Attribute links, SDT custom type references, Domain references and WorkWithForWeb transaction/action/link references

## Agent actions

- gerar indice com `utilities/genexus_kb_intelligence.py build`
- consultar `index-metadata` antes de triagem ampla
- consultar indice derivado
- usar `impact-basic` antes de alterar objeto coberto pelo indice
- usar `functional-trace-basic` apenas como triagem inicial
- validar casos sinteticos com `validate-queries` quando o indice virar gate
- decidir rebuild ou sync

## Response rule

Para respostas funcionais, separar evidencia direta, leitura adicional, inferencia forte e hipotese. Relacao tecnica direta nao e prova completa de comportamento runtime.

## Source paths

- `xpz-index-triage/SKILL.md`
- `17-kb-intelligence-fase-6-contrato.md`
- `22-kb-intelligence-fase-6-contrato-functional-trace-basic.md`
- `29-kb-intelligence-estudo-update-incremental.md`
- `documentation/guides/kb-intelligence-local-playbook.md`
