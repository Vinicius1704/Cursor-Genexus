# Curadoria Da Plataforma XPZ Local

## Objetivo

Registrar a curadoria generica do repositorio publico `GxBrasilNOficial/GeneXus-XPZ-Skills` para transformar a ideia em uma trilha local do `Cursor-GeneXus`, mantendo o clone integral apenas em `artifacts/temporary`.

## Snapshot analisado

- origem: `https://github.com/GxBrasilNOficial/GeneXus-XPZ-Skills`
- commit baixado: `dba887f1c0625574a0803cfdb0b8fd84310e5ea9`
- destino temporario local: `artifacts/temporary/gxbrasil-genexus-xpz-skills-20260429/`
- regra de persistencia: a copia integral permanece ignorada pelo Git; o versionado e apenas a adaptacao local

## Inventario curatorial

O remoto foi usado como fonte metodologica para uma familia de skills e documentos locais. O inventario bruto de arquivos nao foi versionado como JSON nem como espelho; ele fica recuperavel pelo clone temporario enquanto a analise estiver em andamento.

## Mapa remoto para local

| Remoto | Local |
|--------|-------|
| `README.md` | `documentation/genexus-portal/v10-xpz-platform-track/README.md` |
| `xpz-reader/SKILL.md` | `skills-in-preparation/genexus-xpz-reader/SKILL.md` |
| `xpz-builder/SKILL.md` | `skills-in-preparation/genexus-xpz-builder/SKILL.md` |
| `xpz-sync/SKILL.md` | `skills-in-preparation/genexus-xpz-sync/SKILL.md` |
| `xpz-doc-builder/SKILL.md` | `skills-in-preparation/genexus-xpz-doc-builder/SKILL.md` |
| `xpz-kb-parallel-setup/SKILL.md` | `skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md` |
| `xpz-index-triage/SKILL.md` | `skills-in-preparation/genexus-xpz-index-triage/SKILL.md` |
| `xpz-msbuild-import-export/SKILL.md` | `skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md` |
| `xpz-daemon/SKILL.md` | `skills-in-preparation/genexus-xpz-daemon/SKILL.md` |
| `xpz-kb-parallel-setup/examples/*.ps1` e scripts operacionais | `templates/powershell/xpz-platform/*.example.ps1` |

## Decisoes de adaptacao

- `genexus-xpz-workflow` passa a ser skill guarda-chuva e roteadora.
- A familia `genexus-xpz-*` usa `kb_scope: xpz` e `stack_profile: generic`.
- Scripts remotos entram primeiro como templates sanitizados, nao como comandos oficiais.
- `genexus-xpz-index-triage` depende do gate de `genexus-xpz-kb-parallel-setup`.
- `genexus-xpz-msbuild-import-export` fica auditada como plano externo controlado, nunca como execucao automatica de producao.

## Cobertura Markdown

A Fase 2 adiciona cobertura explicita para os Markdown remotos em `documentation/genexus-portal/v10-xpz-platform-track/04-remote-markdown-coverage.md`. Os documentos numerados, historicos, README, AGENTS, README de scripts e SKILL.md sao tratados por mapa de cobertura e capitulos curados, sem copia literal.

## Atualizacao incremental

Depois da curadoria inicial, o commit remoto `1701a40b91a372613d7035a46dd095a9735f8a94` foi assimilado sem alterar a contagem de 82 Markdown. A analise incremental fica em `documentation/analyses/2026-04-29-gxbrasil-xpz-skills-incremental-update.md` e adiciona SourceSanity, colisao deterministica de pacote, revisao por blocos, gate de `Procedure` de relatorio, metadata wrapper, setup audit, drift de metadados e ordem de importacao WorkWithPlus.

Rodada posterior: o snapshot `5b6c094ac2eb8b8ac5ea01c6d12e03c985ebe85b` elevou a cobertura para 88 Markdown, moveu contratos KB Intelligence para `historico/kb-intelligence/...` e adicionou WorkWithWeb CDATA, UCW `gxControlType`, metodologia KB Intelligence, `xpz-msbuild-build`, `xpz-skills-setup`, runtime freshness, KB consistency, transaction coherence, import envelope e wrapper inventory. A cobertura atual fica no manifesto da Knowledge Layer e no capitulo `04-remote-markdown-coverage.md`.

## Limites

Esta analise nao certifica comportamento runtime, importacao GeneXus ou build. Ela apenas registra a transformacao do material remoto em contratos locais reutilizaveis.
