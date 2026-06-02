---
name: genexus-xpz-index-triage
description: Triagem por indice KbIntelligence derivado de XPZ/XML, sempre dependente do gate de pasta paralela.
id: genexus-xpz-index-triage
titulo: GeneXus XPZ Index Triage
stack_profile: generic
skill_type: triage
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/guides/kb-intelligence-local-playbook.md
  - ../../documentation/guides/xpz-end-to-end-operational-playbook.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-kb-parallel-setup/SKILL.md
  - ../genexus-xpz-reader/SKILL.md
maturidade: audited
tags:
  - genexus
  - xpz
  - index
  - triage
  - kbintelligence
---

# GeneXus XPZ Index Triage

## Purpose

Responder perguntas de triagem usando indice derivado de XPZ/XML somente depois que a pasta paralela e o gate operacional confirmam que a base de consulta e confiavel.

## When to use

- Ao buscar objetos, chamadas, Parts ou padroes em um indice derivado
- Ao priorizar investigacao sem abrir diretamente XML ou SQLite fora de gate
- Ao preparar resposta funcional baseada em evidencias de indice
- Ao usar `functional-trace-basic` como roteiro de leitura antes de abrir XML oficial

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [KB Intelligence Local Playbook](../../documentation/guides/kb-intelligence-local-playbook.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)

## Workflow

1. Confirme que `genexus-xpz-kb-parallel-setup` executou o gate e liberou consulta.
2. Confirme que o indice foi gerado por `utilities/genexus_kb_intelligence.py`, nao por script externo sem contrato local.
3. Consulte `index-metadata` antes de qualquer busca ampla.
4. Compare `schema_version = 2`, `input_kind`, `last_index_build_run_at`, catalogo efetivo e metadata explicita de materializacao quando houver.
5. Consulte o indice derivado em vez de ler SQLite ou XML bruto diretamente.
6. Diferencie resultado encontrado, resultado ausente e indice possivelmente desatualizado.
7. Aponte quando e necessario rebuild de indice ou novo sync.
8. Use o indice para ordenar a leitura, mas feche semantica funcional no XML oficial.
9. Rotule a resposta como evidencia direta, leitura adicional do XML, inferencia forte ou hipotese.
10. Documente a consulta em termos genericos, sem fixar nomes de KB de terceiros.

## CLI contract

Build:

```bash
python utilities/genexus_kb_intelligence.py build --input PATH --input-kind auto --output-path PATH
```

Use `--parallel-kb-root PATH` ou `--catalog-override-path PATH` apenas quando houver override local auditavel do catalogo de tipos.

Query:

```bash
python utilities/genexus_kb_intelligence.py query --index-path PATH --query QUERY --format json
```

Validation:

```bash
python utilities/genexus_kb_intelligence.py validate-queries --index-path PATH --validation-cases-path PATH
```

Supported query names:

- `index-metadata`
- `search-objects`
- `list-by-type`
- `attribute-info`
- `transaction-writable-attributes`
- `object-info`
- `who-uses`
- `what-uses`
- `show-evidence`
- `impact-basic`
- `functional-trace-basic`

## Guardrails

- Nao consultar SQLite ou XML diretamente quando o gate estiver bloqueado.
- Nao tratar ausencia no indice como prova de inexistencia sem verificar frescor do indice.
- Nao divulgar paths locais, nomes reais de KB ou dados privados.
- Nao usar esta skill para editar XPZ.
- Nao aceitar schema ausente ou incompativel; exigir rebuild.
- Nao aceitar indice schema 1; exigir rebuild com o motor atual.
- Nao contornar `QUERY_NOT_SEMANTIC_FOR_TYPE`; use diagnostico minimo ou leitura controlada quando o catalogo marcar o tipo como nao consultavel.
- Nao usar casos de validacao derivados de KB real em arquivos versionados.
- Nao responder semantica funcional apenas com SQLite quando o XML oficial for necessario.

## Outputs

- Resultado de triagem com nivel de confianca
- Lista de evidencias consultadas no indice
- Recomendacao de rebuild, sync ou leitura estrutural quando necessario
- Separacao entre evidencia direta, inferencia e pendencia quando a consulta for funcional

## Handoff

- Se o gate nao existir ou falhar, volte para `genexus-xpz-kb-parallel-setup`.
- Se a pergunta exigir leitura estrutural do pacote, use `genexus-xpz-reader`.
- Se a triagem pedir alteracao de objeto, use `genexus-xpz-builder`.
- Se o indice estiver defasado, volte para `genexus-xpz-sync` ou rode rebuild autorizado.
