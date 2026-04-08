---
id: v08-laboratorio-k2b-e-segregacao
titulo: Laboratorio K2B e segregacao
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: exercicios isolados para validar autoria K2B sem vazamento de outros stacks
tipo: capitulo
stack_profile: k2b
frameworks:
  - genexus
  - gam
  - k2btools
fontes_principais:
  - README.md
  - 01-k2b-authoring.md
  - 02-k2b-menu-e-security.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-k2b-authoring.md
  - 02-k2b-menu-e-security.md
  - ../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md
tags:
  - laboratorio
  - k2b
  - segregacao
---

# Laboratorio K2B e segregacao

## Leitura executiva

Este laboratorio existe para exercitar K2BTools com isolamento real. A regra e simples: qualquer ajuste pratico precisa permanecer dentro do stack `k2b`, com menu, seguranca e objetos custom observados de fora para dentro.

## Cenarios de laboratorio

1. Abra o laboratorio dedicado e confirme `K2BToolsStatus=Active` antes de tocar em qualquer objeto.
2. Faca uma mudanca pequena de menu, regenere a superficie `K2BListAll*` e valide que a customizacao continua fora do gerado.
3. Verifique um caminho de seguranca em `K2BFSG.FastStartGAMMenu` sem editar o artefato base.
4. Coloque uma `Procedure` ou API custom ao lado do pattern para garantir que a regra de negocio continue desacoplada.
5. Exercite uma tela de negocio apoiada por `WWPedido` sem tratar a superficie `WW` como regra do pattern.
6. Valide a convivencia entre API custom e menu/seguranca do stack.
7. Teste um fluxo de carga ou inicializacao sem copiar objetos gerados para o laboratorio.
8. Feche o laboratorio registrando o que e gerado, o que e custom e o que continua hipotese.

## Receita de segregacao

1. Trate `K2BTools` e `GAM` como dependencias obrigatorias do laboratorio.
2. Preserve a separacao entre gerado e autoral.
3. Se o pedido exigir outra trilha, interrompa o laboratorio e volte para o selector.
4. Registre toda prova pratica no laboratorio dedicado antes de considerar a tarefa pronta.

## Riscos e limites

- Alterar objeto gerado quebra a reproducibilidade do laboratorio.
- Menu visivel nao equivale a permissao valida sem checagem de acesso.

## Uso pratico

- Use este capitulo quando o stack ja estiver confirmado como `k2b`.
- Consulte o volume generic apenas para decidir o tipo de objeto quando a tarefa ainda estiver ambigua.
