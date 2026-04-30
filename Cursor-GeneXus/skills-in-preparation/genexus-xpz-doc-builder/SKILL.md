---
name: genexus-xpz-doc-builder
description: Geracao de documentacao Markdown derivada de XPZ/XML sanitizado, mantendo diferenca entre snapshot oficial e artefato gerado.
id: genexus-xpz-doc-builder
titulo: GeneXus XPZ Doc Builder
stack_profile: generic
skill_type: authoring
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/guides/xpz-end-to-end-operational-playbook.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-reader/SKILL.md
  - ../genexus-xpz-sync/SKILL.md
maturidade: audited
tags:
  - genexus
  - xpz
  - documentation
  - markdown
  - builder
---

# GeneXus XPZ Doc Builder

## Purpose

Gerar ou atualizar documentacao Markdown a partir de leitura XPZ/XML sanitizada, sem transformar inventario real de terceiros em memoria permanente do repositorio.

## When to use

- Ao criar resumo humano de estrutura XPZ sem expor dados privados
- Ao atualizar docs locais depois de sync ou curadoria
- Ao derivar tabelas de objetos, Parts, riscos e pendencias a partir de amostras permitidas

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)

## Workflow

1. Leia a entrada com `genexus-xpz-reader` e confirme que o conteudo pode ser documentado.
2. Remova ou generalize nomes de KB, caminhos, usuarios, servidores e identificadores sensiveis.
3. Separe secoes confirmadas, inferencias e limites de validacao.
4. Atualize Markdown local com conteudo generico e rastreavel.
5. Indique quando a documentacao depende de um XPZ especifico mantido fora do versionamento.

## Guardrails

- Nao versionar JSON bruto de inventario em `documentation/analyses`.
- Nao publicar paths privados, nomes de usuarios, nomes de KB de terceiros ou dados de negocio.
- Nao apresentar doc derivada como evidencia de build ou runtime.
- Nao copiar README remoto como espelho; reescrever para o contrato local.

## Outputs

- Documento Markdown sanitizado
- Tabela ou checklist generico de estrutura XPZ
- Lista de lacunas que exigem nova leitura, importacao manual ou build real

## Handoff

- Para atualizar XML operacional antes da doc, use `genexus-xpz-sync`.
- Para consultar indice derivado, use `genexus-xpz-index-triage`.
- Para validar linguagem e contrato do workspace, rode `workspace_contracts.py`.
