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
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-kb-parallel-setup/SKILL.md
  - ../genexus-xpz-reader/SKILL.md
maturidade: seed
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

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)

## Workflow

1. Confirme que `genexus-xpz-kb-parallel-setup` executou o gate e liberou consulta.
2. Consulte o indice derivado em vez de ler SQLite ou XML bruto diretamente.
3. Diferencie resultado encontrado, resultado ausente e indice possivelmente desatualizado.
4. Aponte quando e necessario rebuild de indice ou novo sync.
5. Documente a consulta em termos genericos, sem fixar nomes de KB de terceiros.

## Guardrails

- Nao consultar SQLite ou XML diretamente quando o gate estiver bloqueado.
- Nao tratar ausencia no indice como prova de inexistencia sem verificar frescor do indice.
- Nao divulgar paths locais, nomes reais de KB ou dados privados.
- Nao usar esta skill para editar XPZ.

## Outputs

- Resultado de triagem com nivel de confianca
- Lista de evidencias consultadas no indice
- Recomendacao de rebuild, sync ou leitura estrutural quando necessario

## Handoff

- Se o gate nao existir ou falhar, volte para `genexus-xpz-kb-parallel-setup`.
- Se a pergunta exigir leitura estrutural do pacote, use `genexus-xpz-reader`.
- Se a triagem pedir alteracao de objeto, use `genexus-xpz-builder`.
