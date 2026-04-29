---
id: v10-xpz-msbuild-headless-and-daemon
titulo: MSBuild Headless E Daemon XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - 04-remote-markdown-coverage.md
confianca_maxima: sinal fraco
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md
  - ../../../templates/README.md
tags:
  - portal
  - generic
  - xpz
  - msbuild
  - daemon
---

# MSBuild Headless E Daemon XPZ

Este capitulo consolida a base operacional remota sobre MSBuild/headless e a ideia de daemon XPZ. No workspace local, estes fluxos continuam experimentais e controlados.

## MSBuild/headless

Antes de import/export real, o agente deve executar apenas probe de ambiente: localizar ferramenta, versao, parametros esperados e caminho de log. A importacao real exige aprovacao explicita, backup externo e log completo.

## Daemon

Daemon ou Task Scheduler so deve observar pasta operacional declarada, preferencialmente pasta paralela. O fluxo manual precisa passar primeiro; automacao vem depois, com comandos de status, stop e rollback documentados.

## Templates locais

Os exemplos em `templates/powershell/xpz-platform/` sao guardrails de partida. Eles fazem preview ou falham antes de uma acao real, justamente para evitar que um template seja confundido com comando pronto.

## Uso local

- use `genexus-xpz-msbuild-import-export` para probe e plano controlado
- use `genexus-xpz-daemon` para rotina supervisionada
- use `genexus-xpz-sync` antes de automatizar sync recorrente
