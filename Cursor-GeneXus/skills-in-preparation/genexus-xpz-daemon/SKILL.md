---
name: genexus-xpz-daemon
description: Automacao recorrente por agendamento local para observar pasta XPZ e disparar sync/documentacao dentro de limites controlados.
id: genexus-xpz-daemon
titulo: GeneXus XPZ Daemon
stack_profile: generic
skill_type: orchestration
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-sync/SKILL.md
  - ../genexus-xpz-doc-builder/SKILL.md
  - ../genexus-xpz-kb-parallel-setup/SKILL.md
maturidade: seed
tags:
  - genexus
  - xpz
  - daemon
  - scheduler
  - automation
---

# GeneXus XPZ Daemon

## Purpose

Descrever automacao local recorrente para observar uma pasta XPZ e disparar sync, documentacao ou rebuild de indice somente depois de gate e configuracao explicita.

## When to use

- Ao transformar um fluxo manual de sync em rotina supervisionada
- Ao configurar observacao de pasta via Task Scheduler ou mecanismo equivalente
- Ao revisar status, start, stop ou remocao de uma rotina local

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates PowerShell XPZ](../../templates/README.md)

## Workflow

1. Confirme a pasta observada, a pasta paralela de destino e o gate operacional.
2. Defina intervalo, usuario executor, logs e acao permitida.
3. Teste o fluxo manual antes de criar agendamento.
4. Registre comando, status, caminho de log e procedimento de rollback.
5. Revise periodicamente se o daemon ainda aponta para pastas validas.

## Guardrails

- Nao criar tarefa agendada sem aprovacao explicita do usuario.
- Nao rodar como administrador sem necessidade demonstrada.
- Nao observar pasta real de KB quando a intencao e pasta paralela.
- Nao ocultar logs ou falhas de sync.

## Outputs

- Plano de daemon com escopo e limites
- Comandos de status/start/stop/remove quando aplicavel
- Checklist de seguranca antes de habilitar automacao

## Handoff

- Para sync manual antes do daemon, use `genexus-xpz-sync`.
- Para preparar a pasta paralela e gate, use `genexus-xpz-kb-parallel-setup`.
- Para atualizar documentacao apos sync, use `genexus-xpz-doc-builder`.
