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
tags:
  - portal
  - generic
  - xpz
  - markdown
  - coverage
---

# Cobertura Markdown Remota XPZ

Este capitulo registra a cobertura local dos arquivos Markdown do snapshot remoto `GxBrasilNOficial/GeneXus-XPZ-Skills`. A regra local permanece a mesma: os documentos sao curados e reescritos como orientacao generica; a copia bruta fica apenas em `artifacts/temporary`.

O manifesto da Knowledge Layer acompanha o commit curatorial atual `1701a40b91a372613d7035a46dd095a9735f8a94`, mantendo os mesmos 82 Markdown cobertos e adicionando a assimilacao incremental de SourceSanity, revisao por blocos, colisao deterministica de pacote, `Procedure` de relatorio, metadata wrapper, setup audit, drift de metadados e importacao WorkWithPlus faseada.

## Mapa de tratamento

- docs de base empirica e XML: consolidados em `05-empirical-xml-corpus.md`
- docs de familia de objetos, risco e guia de agente: consolidados em `06-object-families-risk-and-agent.md`
- docs KB Intelligence, scripts e historico tecnico: consolidados em `07-kb-intelligence-track.md`
- docs MSBuild/headless e daemon: consolidados em `08-msbuild-headless-and-daemon.md`
- docs historicos, inventario publico e pendencias: consolidados em `09-history-and-traceability.md`
- regras incrementais de SourceSanity, pacotes, relatorios, metadata wrapper, setup audit e drift: consolidadas em `11-source-sanity-package-and-drift-gates.md`
- `xpz-*/SKILL.md`: portados para `skills-in-preparation/genexus-xpz-*`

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
02-regras-operacionais-e-runtime.md
03-risco-e-decisao-por-tipo.md
04-webpanel-familias-e-templates.md
05-transaction-familias-e-templates.md
05b-procedure-relatorio-familias-e-templates.md
06-padroes-de-objeto-e-nomenclatura.md
07-open-points-e-checklist.md
08-guia-para-agente-gpt.md
09-inventario-e-rastreabilidade-publica.md
10-base-operacional-msbuild-headless.md
10-matriz-part-types-por-tipo.md
11-campos-estaveis-vs-variaveis.md
11-plano-kb-intelligence-incremental.md
12-diffs-estruturais-por-tipo.md
14-kb-intelligence-fase-3-contrato.md
16-kb-intelligence-fase-5-contrato.md
17-kb-intelligence-fase-6-contrato.md
18-kb-intelligence-fase-6-roteiro-investigacao-funcional.md
19-kb-intelligence-fase-6-exemplos-investigacao-funcional.md
21-kb-intelligence-fase-6-checklist-operacional-agente.md
22-kb-intelligence-fase-6-contrato-functional-trace-basic.md
23-kb-intelligence-fase-6-exemplos-functional-trace-basic.md
26-kb-intelligence-fase-6-verificacao-pos-filtro.md
27-kb-intelligence-fase-6-primeira-resposta-funcional.md
29-kb-intelligence-estudo-update-incremental.md
999-ideias-pendentes.md
AGENTS.md
README.md
historico/README.md
historico/base-geral/2026-03-validacoes-e-reclassificacoes.md
historico/kb-intelligence/12-kb-intelligence-fase-1-contrato.md
historico/kb-intelligence/13-kb-intelligence-fase-2-contrato.md
historico/kb-intelligence/15-kb-intelligence-fase-4-contrato.md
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
historico/kb-intelligence/24-kb-intelligence-fase-6-status-operacional.md
historico/kb-intelligence/25-kb-intelligence-fase-6-estabilizacao-curta.md
historico/kb-intelligence/28-kb-intelligence-fase-6-encerramento.md
historico/kb-intelligence/PROMPT-retomada-kb-intelligence-fase-6.md
historico/sugestoes-externas/2026-04-plano-genexus-kb-intelligence-v1-sugestao-externa.md
scripts/README-kb-intelligence.md
xpz-builder/SKILL.md
xpz-daemon/SKILL.md
xpz-doc-builder/SKILL.md
xpz-index-triage/SKILL.md
xpz-kb-parallel-setup/SKILL.md
xpz-msbuild-import-export/SKILL.md
xpz-reader/SKILL.md
xpz-sync/SKILL.md
```

## Criterio de cobertura

Um Markdown remoto e considerado coberto quando sua funcao operacional aparece em um capitulo local, uma skill local ou template sanitizado. Cobertura nao significa copia literal, nem promessa de comportamento GeneXus fora das validacoes locais.
