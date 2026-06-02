---
name: genexus-xpz-workflow
description: Roteador da plataforma XPZ local para leitura, autoria, sincronizacao, documentacao, pasta paralela, triagem, MSBuild e daemon.
id: genexus-xpz-workflow
titulo: GeneXus XPZ Platform Workflow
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
  - ../genexus-xpz-reader/SKILL.md
  - ../genexus-xpz-builder/SKILL.md
  - ../genexus-xpz-sync/SKILL.md
  - ../genexus-xpz-doc-builder/SKILL.md
  - ../genexus-xpz-kb-parallel-setup/SKILL.md
  - ../genexus-xpz-index-triage/SKILL.md
  - ../genexus-xpz-msbuild-import-export/SKILL.md
  - ../genexus-xpz-msbuild-build/SKILL.md
  - ../genexus-xpz-daemon/SKILL.md
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: audited
tags:
  - genexus
  - xpz
  - platform
  - workflow
  - skills
---

# GeneXus XPZ Platform Workflow

## Purpose

Roteiar trabalhos XPZ para a skill correta da plataforma local, mantendo uma separacao clara entre leitura estrutural, autoria conservadora, sincronizacao, documentacao, pasta paralela, triagem por indice, automacao controlada e validacao.

## When to use

- Quando a tarefa envolve XPZ, XML exportado do GeneXus ou pacote para importacao
- Quando ainda nao esta claro se a acao e leitura, criacao, sincronizacao, documentacao ou automacao
- Quando uma conversa precisa combinar varias etapas da trilha XPZ sem tratar scripts remotos como oficiais

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [KB Intelligence Local Playbook](../../documentation/guides/kb-intelligence-local-playbook.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Contratos do workspace](../../documentation/guides/plataforma-de-contratos-do-workspace.md)

## Workflow

1. Rode `python utilities/genexus_knowledge.py preflight --task "<tarefa>" --json` antes de agir em tarefas GeneXus/XPZ.
2. Classifique a intencao: ler, gerar, sincronizar, documentar, preparar pasta paralela, consultar indice, usar MSBuild ou observar pasta.
3. Encaminhe leitura e diagnostico estrutural para `genexus-xpz-reader`.
4. Encaminhe criacao, clonagem ou empacotamento conservador para `genexus-xpz-builder`.
5. Encaminhe alinhamento entre XPZ exportado e arquivo XML oficial para `genexus-xpz-sync`.
6. Encaminhe materializacao de documentacao derivada para `genexus-xpz-doc-builder`.
7. Encaminhe ambiente paralelo e gate operacional para `genexus-xpz-kb-parallel-setup`.
8. Encaminhe consultas em indice derivado para `genexus-xpz-index-triage` e use o playbook local de KB Intelligence como contrato.
9. Encaminhe import/export headless controlado para `genexus-xpz-msbuild-import-export`.
10. Encaminhe specify/generate/build pos-import, watcher, runtime freshness, KB consistency e reorg controlado para `genexus-xpz-msbuild-build`.
11. Encaminhe automacao recorrente por agendamento para `genexus-xpz-daemon`.
12. Se o preflight retornar cards de SourceSanity, permissao explicita de import/build, delta-only package, colisao de pacote, `Procedure` de relatorio, metadata wrapper, setup audit, revisao por blocos, drift de metadados, WorkWithPlus, WorkWithWeb CDATA, UCW `gxControlType`, runtime freshness, transaction coherence ou KB consistency, trate-os como gates antes de executar a etapa roteada.

## Guardrails

- Nao afirmar sucesso de importacao, build ou runtime sem evidencia externa.
- Nao inventar GUIDs, tipos de Part, paths de KB ou nomes reais de artefatos de terceiros.
- Nao versionar inventario bruto de KB, XPZ externo ou copia integral do remoto fora de `artifacts/temporary`.
- Tratar scripts PowerShell desta fase como templates operacionais sanitizados, nao como CLI oficial.
- Preferir caminhos relativos do workspace em skills, docs e templates versionados.
- Tratar guardrails retornados pelo preflight da Knowledge Layer como restricoes da tarefa.
- Nunca inferir permissao para import automatico ou build pos-import a partir do contexto; sempre perguntar e registrar permissao separada.
- Separar XML bem-formado de Source provavelmente importavel em tarefas de empacotamento.
- Manter pacote XPZ como delta-only: somente objetos novos/alterados e dependencias minimas.
- Bloquear `KnowledgeBase`, `Version`, `Environment`, catalogo global `Attributes`, export amplo e import de KB information em pacote de importacao.
- Tratar SQLite de KB Intelligence como derivado, regeneravel e bloqueavel por metadata.
- Nao tratar ausencia no indice como prova de inexistencia.
- Nao permitir reorg, Fix, build, watcher real ou setup global de skills sem aprovacao explicita e handoff externo.

## Outputs

- Skill de destino escolhida para a tarefa XPZ
- Sequencia operacional segura para a etapa solicitada
- Lista de evidencias e validacoes necessarias antes de qualquer conclusao

## Handoff

- Use `genexus-authoring-foundations` quando a etapa exigir sintaxe GeneXus.
- Use `genexus-validation-and-gxtest` quando houver erro de compilacao, warning ou validacao de pacote.
- Volte a este roteador quando a tarefa XPZ trocar de natureza durante a execucao.
