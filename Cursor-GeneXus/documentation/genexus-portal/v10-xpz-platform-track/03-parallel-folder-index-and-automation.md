---
id: v10-xpz-parallel-folder-index-and-automation
titulo: Pasta Paralela Indice E Automacao
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
confianca_maxima: confirmado
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md
tags:
  - portal
  - generic
  - xpz
  - kbintelligence
  - automation
---

# Pasta Paralela Indice E Automacao

A pasta paralela existe para impedir que leitura, sync, indice e automacao toquem a KB real por acidente. Ela deve ter gate antes de qualquer consulta derivada ou rotina recorrente.

## Gate operacional

O gate confirma que a pasta alvo parece ser a area operacional esperada, que os subdiretorios existem e que a entrada de XPZ/XML esta no lugar certo. Se o gate falhar, a proxima acao e corrigir a estrutura, nao consultar XML ou SQLite por atalho.

## Indice derivado

`genexus-xpz-index-triage` depende conceitualmente de `genexus-xpz-kb-parallel-setup`. A consulta so deve acontecer depois do gate, e ausencia no indice deve ser tratada como sinal, nao como prova absoluta.

## MSBuild e daemon

MSBuild/headless permanece experimental e controlado. Daemon ou Task Scheduler so entram depois que o fluxo manual foi validado e o usuario aprovou a automacao.

## Skills principais

Use [genexus-xpz-kb-parallel-setup](../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md), [genexus-xpz-index-triage](../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md), [genexus-xpz-msbuild-import-export](../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md) e [genexus-xpz-daemon](../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md).
