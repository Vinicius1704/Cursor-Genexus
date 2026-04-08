---
id: v09-wwp-laboratorio-e-segregacao
titulo: Laboratorio WWP e segregacao
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: exercicios isolados para validar autoria WWP sem vazamento de outros stacks
tipo: capitulo
stack_profile: wwp
frameworks:
  - genexus
  - gam
  - workwithplus
fontes_principais:
  - README.md
  - 01-wwp-authoring.md
  - 02-wwp-prompts-e-dynamic-forms.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-wwp-authoring.md
  - 02-wwp-prompts-e-dynamic-forms.md
  - 04-menu-perfil-e-gam-no-stack-wwp.md
  - 06-dynamic-forms-em-cenario-real.md
  - ../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md
tags:
  - laboratorio
  - wwp
  - segregacao
---

# Laboratorio WWP e segregacao

## Leitura executiva

Este laboratorio existe para exercitar WorkWithPlus com isolamento real. A prova pratica deve acontecer apenas no stack `wwp`, com `WWPBaseObjects`, `Dynamic Forms`, `GAMWW*` e telas `WW` estudados como partes do mesmo ecossistema.

## Cenarios de laboratorio

1. Abra o laboratorio dedicado e confirme o tema `WorkWithPlusDS`.
2. Valide uma tela `WW` de negocio como `PessoaWW` sem mexer na camada `WWPBaseObjects`.
3. Exercite filtro e export em `SolicitacaoServicoWW`.
4. Trace o fluxo de menu por `WWPBaseObjects.LoadMenu_GAMMenu` e `GAMWWAppMenus`.
5. Valide um formulario dinamico com `WWP_Form` e `WWP_FormInstance`.
6. Teste uma API protegida por `GAM`, como `WhatsAppAPI`, separando contrato e UI.
7. Observe uma funcionalidade de notificacao ou discussions sem acoplar regra de negocio na infraestrutura.
8. Feche o laboratorio registrando o que e objeto de negocio, o que e `WWPBaseObjects` e o que ainda e hipotese.

## Receita de segregacao

1. Trate `WorkWithPlus` e `GAM` como dependencias obrigatorias do laboratorio.
2. Preserve a separacao entre objetos `WW` de negocio e infraestrutura `WWPBaseObjects`.
3. Se o pedido exigir `K2BTools`, interrompa o laboratorio e volte para o selector.
4. Registre toda prova pratica no laboratorio dedicado antes de considerar a tarefa pronta.

## Riscos e limites

- Nao use a instalacao `k2b` para validar esta trilha.
- Nao use `K2BFSG` ou `K2BListAll*` como referencia nesta area.

## Uso pratico

- Use este capitulo quando o stack ja estiver confirmado como `wwp`.
- Consulte o volume generic apenas para decidir o tipo de objeto quando a tarefa ainda estiver ambigua.
