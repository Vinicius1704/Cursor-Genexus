---
id: v10-xpz-object-families-risk-and-agent
titulo: Familias Risco E Agente XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - 04-remote-markdown-coverage.md
confianca_maxima: sinal forte
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-workflow/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-builder/SKILL.md
  - ../../../skills-in-preparation/genexus-validation-and-gxtest/SKILL.md
tags:
  - portal
  - generic
  - xpz
  - risk
  - agent
---

# Familias Risco E Agente XPZ

Este capitulo consolida documentos remotos sobre WebPanel, Transaction, Procedure de relatorio, padroes de nomenclatura, risco por tipo, checklist e guia para agente.

## Familias de objeto

Cada familia tem superficie estrutural propria. WebPanels tendem a depender de Events e Layout; Transactions dependem de Structure, Rules e Events; Procedures dependem de Source, Rules e parametros. O workflow local precisa escolher template e validacao de acordo com a familia.

## Risco por tipo

Risco cresce quando a alteracao envolve layout visual, estrutura transacional, security, chamadas entre objetos, partes sem referencia clara ou importacao em KB com dependencias desconhecidas. Mudancas em Source isolado costumam ser mais controlaveis, mas ainda exigem variaveis declaradas e validacao.

## Checklist de agente

1. confirmar objetivo e artefato de entrada
2. ler estrutura antes de editar
3. classificar familia e risco
4. reaproveitar referencia da mesma KB
5. declarar limites de confianca
6. validar localmente e separar validacao externa

## Padroes de nomes

Padroes de nomenclatura ajudam a classificar objeto, mas nao provam tipo, uso ou compatibilidade. O agente deve tratar nome como sinal e XML como evidencia principal.

## Uso local

- comece por `genexus-xpz-workflow`
- use `genexus-xpz-builder` para autoria conservadora
- use `genexus-validation-and-gxtest` para erro de importacao, especificacao ou build
