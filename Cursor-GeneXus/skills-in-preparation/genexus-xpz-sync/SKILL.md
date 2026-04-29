---
name: genexus-xpz-sync
description: Sincronizacao controlada entre XPZ exportado pelo IDE e arquivo XML oficial ou pasta paralela.
id: genexus-xpz-sync
titulo: GeneXus XPZ Sync
stack_profile: generic
skill_type: adapter
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-reader/SKILL.md
  - ../genexus-xpz-doc-builder/SKILL.md
  - ../genexus-xpz-kb-parallel-setup/SKILL.md
maturidade: seed
tags:
  - genexus
  - xpz
  - sync
  - adapter
  - xml
---

# GeneXus XPZ Sync

## Purpose

Orientar a sincronizacao entre XPZ exportado pelo GeneXus IDE e uma copia XML operacional, preservando fonte oficial, rastreabilidade e separacao entre snapshot, derivado e artefato gerado.

## When to use

- Ao receber um XPZ exportado pelo IDE e precisar atualizar uma pasta paralela
- Ao consolidar mudancas geradas em XML sem editar diretamente o arquivo oficial
- Ao preparar entrada para documentacao ou indice derivado

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates PowerShell XPZ](../../templates/README.md)

## Workflow

1. Confirme qual artefato e oficial: XPZ exportado, XML materializado, pasta paralela ou indice derivado.
2. Leia o XPZ com `genexus-xpz-reader` antes de qualquer atualizacao.
3. Atualize somente a copia operacional definida pelo fluxo local; mantenha o original intacto.
4. Registre origem, data, commit ou hash disponivel e escopo da atualizacao.
5. Acione documentacao ou indice apenas depois de materializar o XML esperado.

## Guardrails

- Nao editar diretamente arquivo oficial de KB ou pasta proprietaria fora de um gate explicito.
- Nao tratar template PowerShell como comando oficial sem revisao posterior.
- Nao misturar snapshot antigo com XPZ novo sem registrar origem e risco.
- Nao versionar XML real de KB externa.

## Outputs

- Plano de sync com origem, destino e evidencia
- XML operacional atualizado quando o gate permitir
- Lista de documentos ou indices que precisam ser reconstruidos

## Handoff

- Para preparar a pasta paralela e gate, use `genexus-xpz-kb-parallel-setup`.
- Para gerar documentacao derivada apos sync, use `genexus-xpz-doc-builder`.
- Para automacao recorrente, use `genexus-xpz-daemon`.
