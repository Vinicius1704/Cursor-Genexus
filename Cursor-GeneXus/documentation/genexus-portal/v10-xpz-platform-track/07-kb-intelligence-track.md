---
id: v10-xpz-kb-intelligence-track
titulo: Trilha KB Intelligence XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - 04-remote-markdown-coverage.md
confianca_maxima: sinal forte
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-sync/SKILL.md
tags:
  - portal
  - generic
  - xpz
  - kbintelligence
  - index
---

# Trilha KB Intelligence XPZ

Este capitulo consolida os Markdown remotos sobre KB Intelligence, contratos de fase, investigacao funcional, `functional-trace-basic`, update incremental, scripts e historico operacional.

## Modelo local

KB Intelligence entra como indice derivado de uma pasta paralela, nunca como atalho para ler diretamente SQLite ou XML fora de gate. O fluxo local exige que `genexus-xpz-kb-parallel-setup` libere a estrutura antes de `genexus-xpz-index-triage`.

## Contratos de consulta

Consultas funcionais devem registrar pergunta, escopo, fonte derivada, filtros aplicados e nivel de confianca. Resultado ausente no indice e sinal de investigacao, nao prova absoluta de inexistencia.

## Update incremental

O estudo remoto de update incremental vira diretriz local: preferir atualizacao pequena quando o gate, a origem e o delta sao confiaveis; preferir rebuild completo quando ha duvida sobre frescor do indice.

## Historico

Os documentos historicos do remoto registram evolucao de fases. No workspace local, eles sao tratados como memoria de projeto externo e entram apenas como aprendizado metodologico: fases, estabilizacao, checkpoints, validacao e encerramento.

## Uso local

- preparar pasta paralela e gate antes de consultar
- reconstruir indice quando sync mudar a entrada
- manter respostas funcionais separando evidencia, inferencia e pendencia
