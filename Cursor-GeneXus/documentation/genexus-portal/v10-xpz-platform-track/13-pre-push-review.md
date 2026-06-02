---
id: v10-xpz-pre-push-review
titulo: Revisao Pre Push XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - ../../genexus-knowledge/cards/remote-markdown/remote-13-revisao-pre-push-md.md
  - ../../../templates/powershell/xpz-platform/Invoke-PrePushMechanicalChecks.example.ps1
confianca_maxima: sinal forte
relacionados:
  - 04-remote-markdown-coverage.md
  - 11-source-sanity-package-and-drift-gates.md
tags:
  - portal
  - generic
  - xpz
  - pre-push
  - powershell
---

# Revisao Pre Push XPZ

A rotina pre-push curada separa fase mecanica, fase semantica e veredicto humano. PowerShell moderno e requisito operacional para os templates absorvidos; Windows PowerShell 5.1 nao e runtime valido para essa superficie.

## Uso Do Agente

- validar `pwsh` 7.4 ou superior antes de parsear ou executar templates PowerShell;
- rodar checks mecanicos antes de ampliar escopo de alteracao;
- separar achados mecanicos de conclusao semantica;
- registrar `VEREDICTO` sem autoeditar arquivos com base apenas no relatorio.

## Bloqueios

- nao executar GeneXus, MSBuild real ou reorg sem token e backup;
- nao versionar relatorios temporarios de KB externa;
- nao aceitar BOM ou Unicode inesperado em scripts e manifests locais.
