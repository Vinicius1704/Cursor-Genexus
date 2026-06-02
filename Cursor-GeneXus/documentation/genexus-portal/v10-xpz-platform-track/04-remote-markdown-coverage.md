---
id: v10-xpz-remote-markdown-coverage
titulo: Cobertura Markdown Remota XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
confianca_maxima: confirmado
relacionados:
  - 05-empirical-xml-corpus.md
  - 06-object-families-risk-and-agent.md
  - 07-kb-intelligence-track.md
  - 08-msbuild-headless-and-daemon.md
  - 09-history-and-traceability.md
  - 11-source-sanity-package-and-drift-gates.md
  - 12-export-task-labels-and-package-inventory.md
  - 13-pre-push-review.md
tags:
  - portal
  - generic
  - xpz
  - markdown
  - coverage
---

# Cobertura Markdown Remota XPZ

Este capitulo registra a cobertura local dos arquivos Markdown do snapshot remoto `GxBrasilNOficial/GeneXus-XPZ-Skills`. A regra local permanece curatorial: cada documento remoto vira orientacao, contrato, card ou template seguro; a copia bruta continua fora da memoria versionada.

O manifesto da Knowledge Layer acompanha o commit curatorial atual `b00e213f09710cdd2ad5799adc95b3b4a0fb82b6`, com `remote_markdown_count = 105`, `previous_commit = 5b6c094ac2eb8b8ac5ea01c6d12e03c985ebe85b` e 370 commits adicionais desde a rodada anterior. O delta absorvido adiciona export task labels, revisao pre-push, inventario de pacote, checklist de qualidade, responsabilidades por tipo e referencias de manutencao usadas apenas como fonte resumida.

## Mapa de tratamento

- docs de base empirica, WorkWithWeb CDATA e catalogos UCW: consolidados em `05-empirical-xml-corpus.md` e `06-object-families-risk-and-agent.md`
- docs de familia de objetos, risco, Transaction e Procedure: consolidados em `06-object-families-risk-and-agent.md` e nos cards de coerencia
- docs KB Intelligence e historico tecnico movidos: consolidados em `07-kb-intelligence-track.md` e no guia local de metodologia
- docs MSBuild/headless, build pos-import, watcher, runtime freshness e consistencia: consolidados em `08-msbuild-headless-and-daemon.md` e `11-source-sanity-package-and-drift-gates.md`
- docs historicos, backlog e ideias descartadas: consolidados em `09-history-and-traceability.md`
- `xpz-*/SKILL.md`: portados como skills locais auditadas ou como contratos conceituais do workspace

## Arquivos cobertos

```text
00-indice-da-base-genexus-xpz-xml.md
01-base-empirica-geral.md
01a-catalogo-e-padroes-empiricos.md
01b-matriz-part-types-por-tipo.md
01c-campos-estaveis-vs-variaveis.md
01d-diffs-estruturais-por-tipo.md
01e-moldes-sanitizados-core.md
01f-moldes-sanitizados-dados-e-design.md
01g-moldes-sanitizados-componentes-e-fisico.md
01h-moldes-sanitizados-metadados-e-artefatos.md
01j-workwithweb-cdata-padroes.md
02-regras-operacionais-e-runtime.md
03-risco-e-decisao-por-tipo.md
04-webpanel-familias-e-templates.md
04b-ucw-gxcontroltype-reference.md
05-transaction-familias-e-templates.md
05b-procedure-relatorio-familias-e-templates.md
06-padroes-de-objeto-e-nomenclatura.md
07-open-points-e-checklist.md
08-guia-para-agente-gpt.md
09-inventario-e-rastreabilidade-publica.md
10-base-operacional-msbuild-headless.md
10-matriz-part-types-por-tipo.md
10a-gx-export-task-labels.md
11-campos-estaveis-vs-variaveis.md
12-diffs-estruturais-por-tipo.md
13-revisao-pre-push.md
998-ideias-descartadas-e-porque.md
999-ideias-pendentes.md
AGENTS.md
README.md
historico/AGENTS.md
historico/IdeiasImplementadas_202605.md
historico/README.md
historico/base-geral/2026-03-validacoes-e-reclassificacoes.md
historico/base-geral/2026-05-14-import-wrapper-join-cssproperties.md
historico/export-task-label-matrix-20260530/README.md
historico/handoff-export-task-label-dataview-sdp-colega-20260530.md
historico/kb-intelligence/11-plano-kb-intelligence-incremental.md
historico/kb-intelligence/12-kb-intelligence-fase-1-contrato.md
historico/kb-intelligence/13-kb-intelligence-fase-2-contrato.md
historico/kb-intelligence/14-kb-intelligence-fase-3-contrato.md
historico/kb-intelligence/15-kb-intelligence-fase-4-contrato.md
historico/kb-intelligence/16-kb-intelligence-fase-5-contrato.md
historico/kb-intelligence/17-kb-intelligence-fase-6-contrato.md
historico/kb-intelligence/18-kb-intelligence-fase-6-roteiro-investigacao-funcional.md
historico/kb-intelligence/19-kb-intelligence-fase-6-exemplos-investigacao-funcional.md
historico/kb-intelligence/20-kb-intelligence-fase-6-piloto-investigacao-funcional.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-1-validacao-kbexemplo.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-2-dataprovider-validacao-kbexemplo.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-2-encerramento.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-3-encerramento.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-4-encerramento.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-1.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-10.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-11.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-12.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-13.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-14.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-15.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-16.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-17.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-18.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-2.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-3.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-4.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-5.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-6.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-7.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-8.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-9.md
historico/kb-intelligence/2026-04-kb-intelligence-fase-5-triagem-pos-inc18.md
historico/kb-intelligence/21-kb-intelligence-fase-6-checklist-operacional-agente.md
historico/kb-intelligence/22-kb-intelligence-fase-6-contrato-functional-trace-basic.md
historico/kb-intelligence/23-kb-intelligence-fase-6-exemplos-functional-trace-basic.md
historico/kb-intelligence/24-kb-intelligence-fase-6-status-operacional.md
historico/kb-intelligence/25-kb-intelligence-fase-6-estabilizacao-curta.md
historico/kb-intelligence/26-kb-intelligence-fase-6-verificacao-pos-filtro.md
historico/kb-intelligence/27-kb-intelligence-fase-6-primeira-resposta-funcional.md
historico/kb-intelligence/28-kb-intelligence-fase-6-encerramento.md
historico/kb-intelligence/29-kb-intelligence-estudo-update-incremental.md
historico/kb-intelligence/PROMPT-retomada-kb-intelligence-fase-6.md
historico/sugestoes-externas/2026-04-plano-genexus-kb-intelligence-v1-sugestao-externa.md
kb-intelligence-guia-metodologico-agente.md
scripts-maintenance/README.md
scripts/README-kb-intelligence.md
xpz-builder/SKILL.md
xpz-builder/quality-checklist.md
xpz-builder/responsibilities-by-type/api.md
xpz-builder/responsibilities-by-type/dataprovider.md
xpz-builder/responsibilities-by-type/panel.md
xpz-builder/responsibilities-by-type/procedure.md
xpz-builder/responsibilities-by-type/transaction.md
xpz-builder/responsibilities-by-type/webpanel.md
xpz-builder/responsibilities-by-type/workwithforweb.md
xpz-builder/wwp-packaging.md
xpz-daemon/SKILL.md
xpz-doc-builder/SKILL.md
xpz-index-triage/SKILL.md
xpz-kb-parallel-setup/SKILL.md
xpz-msbuild-build/SKILL.md
xpz-msbuild-import-export/SKILL.md
xpz-reader/SKILL.md
xpz-skills-setup/SKILL.md
xpz-sync/SKILL.md
```

## Criterio de cobertura

Um Markdown remoto e considerado coberto quando sua funcao operacional aparece em capitulo local, skill local, card da Knowledge Layer ou template sanitizado. Cobertura nao significa copia literal, execucao oficial de script, nem promessa de comportamento GeneXus fora das validacoes externas reais.
