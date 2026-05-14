---
name: genexus-xpz-kb-parallel-setup
description: Preparacao de pasta paralela XPZ/KbIntelligence com gate operacional antes de sync, indice ou automacao.
id: genexus-xpz-kb-parallel-setup
titulo: GeneXus XPZ KB Parallel Setup
stack_profile: generic
skill_type: orchestration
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
  - ../genexus-xpz-sync/SKILL.md
  - ../genexus-xpz-index-triage/SKILL.md
maturidade: audited
tags:
  - genexus
  - xpz
  - kb
  - parallel
  - gate
---

# GeneXus XPZ KB Parallel Setup

## Purpose

Definir a preparacao de uma pasta paralela para operacoes XPZ, com gate antes de sync, indice, documentacao ou automacao, sem recriar ou apagar material existente de forma destrutiva.

## When to use

- Ao iniciar uma trilha XPZ que precisa de area operacional fora da KB real
- Ao configurar `KbIntelligence` ou pasta de XML derivado
- Ao precisar garantir que scripts e indices so rodam depois de um gate minimo

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [KB Intelligence Local Playbook](../../documentation/guides/kb-intelligence-local-playbook.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates PowerShell XPZ](../../templates/README.md)

## Workflow

1. Defina a raiz paralela e confirme que ela nao e a pasta real da KB.
2. Crie estrutura operacional minima para XPZ, XML derivado, logs e indice.
3. Registre metadados sanitizados de origem, sem caminhos privados no repositorio.
4. Rode o gate de estrutura antes de sync ou consulta de indice.
5. Compare `kb-source-metadata.md`, `index-metadata` e notas locais de `AGENTS.md` ou `README.md` quando houver declaracao de frescor.
6. Quando a pasta paralela tambem gerar XML local para importacao, prever wrapper consultivo de SourceSanity antes do empacotamento.
7. Quando houver wrappers de metadata, valide `Get-*KbMetadata.ps1` com `Test-*KbMetadataWrapper.ps1`; se campos documentados sairem ausentes, corrija o wrapper e rerode o gate sem alterar `kb-source-metadata.md`.
8. Para auditoria curta de pasta existente, use `Test-*KbSetupAudit.ps1` quando disponivel e trate a saida como consolidacao, mantendo gates especificos como evidencia primaria.
9. Inventarie wrappers locais com `Test-*WrapperInventory.ps1` quando a frente depender de metadata, package collision, SourceSanity ou setup audit.
10. So habilite rebuild de indice, consulta ampla ou automacao quando o gate retornar estado valido e sem drift operacional relevante.

## Suggested local shape

```
ParallelRoot/
  xpz/
  xml/
  ObjetosDaKbEmXml/
  KbIntelligence/
    kb-intelligence.sqlite
  logs/
  kb-source-metadata.md
```

`kb-source-metadata.md` deve declarar `last_xpz_materialization_run_at` somente quando houver materializacao real e conhecida. Nao preencher por aproximacao.

`KbIntelligence/kb-intelligence.sqlite` deve ser produzido por:

```bash
python utilities/genexus_kb_intelligence.py build --input ParallelRoot/ObjetosDaKbEmXml --input-kind source-root --output-path ParallelRoot/KbIntelligence/kb-intelligence.sqlite --source-metadata-path ParallelRoot/kb-source-metadata.md
```

## Guardrails

- Nao apagar ou recriar uma pasta existente sem aprovacao explicita.
- Nao executar sync contra pasta de KB real.
- Nao consultar indice derivado se o gate estrutural falhou.
- Nao versionar arquivos de uma KB real nessa trilha.
- Nao inferir frescor de indice por data de arquivo.
- Nao declarar setup concluido se metadados efetivos e documentacao local divergirem.
- Nao declarar wrapper de metadata equivalente se `kb_name`, `source_guid` ou `last_xpz_materialization_run_at` existem no metadata e saem como ausentes.
- Nao usar setup audit como substituto de `Test-*KbGate.ps1`, `Test-*KbMetadataWrapper.ps1`, SourceSanity ou colisao de pacote.
- Nao commitar conteudo da pasta paralela quando ele vier de KB externa.
- Nao usar templates PowerShell como scripts oficiais sem revisao e aprovacao explicita.
- Nao corrigir, copiar, remover ou trocar wrappers em lote sem relatorio previo e aprovacao.

## Outputs

- Estrutura de pasta paralela definida
- Resultado de gate operacional
- Lista de proximas acoes permitidas ou bloqueadas
- Estado de metadata para rebuild/query do KB Intelligence local

## Handoff

- Para sincronizar XPZ depois do gate, use `genexus-xpz-sync`.
- Para consultar indice derivado, use `genexus-xpz-index-triage`.
- Para transformar fluxo recorrente em agendamento, use `genexus-xpz-daemon`.
