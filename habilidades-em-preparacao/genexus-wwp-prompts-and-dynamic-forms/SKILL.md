---
name: genexus-wwp-prompts-and-dynamic-forms
description: Skill generica para orientar tarefas de GeneXus com foco em genexus wwp prompts and dynamic forms.
id: genexus-wwp-prompts-and-dynamic-forms
titulo: Genexus WWP Prompts And Dynamic Forms
stack_profile: wwp
skill_type: authoring
kb_scope: wwp
frameworks:
  - genexus
  - workwithplus
fontes_principais:
  - ../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md
  - ../../documentacao/guias/plataforma-de-contratos-do-workspace.md
relacionados:
maturidade: operational
tags:
  - genexus
  - wwp
  - genexus-wwp-prompts-and-dynamic-forms
---

# Genexus WWP Prompts And Dynamic Forms

## Purpose

Fornecer orientacao operacional generica para o tema `genexus-wwp-prompts-and-dynamic-forms` sem depender de memoria persistida de KBs ou XPZs de terceiros.

## When to use

- quando a tarefa encaixar no foco tecnico desta skill
- quando for necessario decidir o proximo passo com base em stack `wwp`
- quando a entrada externa for temporaria e nao puder virar documentacao permanente

## Primary references

- Leia primeiro as referencias declaradas no front matter.
- Use o portal como navegacao humana e o contrato do workspace como limite operacional.

## Workflow

1. Confirme a stack e o objetivo da tarefa.
2. Trabalhe com caminho explicito para KB ou XPZ quando houver entrada externa.
3. Mantenha qualquer analise derivada fora da superficie versionada.
4. Registre apenas heuristicas genericas que possam ser reutilizadas com seguranca.

## Guardrails

- Nao persistir nomes, aliases, dossies ou inventarios de terceiros.
- Nao promover um caso isolado a regra global sem evidencias adicionais.
- Nao depender de saidas salvas em `documentacao/analises` ou `artefatos/relatorios`.

## Outputs

- orientacao generica
- passos de investigacao ou autoria
- referencia cruzada para portal, contratos e validadores

## Handoff

- Se a tarefa evoluir para implementacao, encaminhe para a trilha de stack correspondente.
- Se a tarefa depender de KB ou XPZ externo, trate a entrada como efemera e descarte os derivados locais apos o uso.
