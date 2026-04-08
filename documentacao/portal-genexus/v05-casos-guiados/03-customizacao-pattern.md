---
id: portal-genexus-v05-03
titulo: Customizacao Sem Quebrar Pattern
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: jornada guiada de extensao segura
tipo: capitulo
stack_profile: generic
frameworks:
  - k2btools
  - workwithplus
  - genexus
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../analises/2026-04-06-externalproject-erp-xpz-dossie.md
confianca_maxima: confirmado
relacionados:
  - 02-classificacao-objeto.md
  - ../v08-trilha-k2btools/01-k2b-authoring.md
  - ../v09-trilha-workwithplus/01-wwp-authoring.md
tags:
  - pattern
  - customizacao
  - extensao
---

# Customizacao Sem Quebrar Pattern

## Leitura executiva

Este caso guiado existe para proteger a manutencao: primeiro identificar a fronteira do pattern, depois decidir o ponto certo de extensao. Isso reduz o risco de alterar artefatos gerados sem necessidade.

## Regra central

Se o framework gerou o objeto, a extensao correta e no ponto de extensibilidade do framework, nao em uma copia manual do gerado.
Isso vale ainda mais para K2BTools e WorkWithPlus, onde a compatibilidade do padrao depende da manutencao pelo proprio pattern.
Isso tambem vale para a escolha da instalacao: extensao `k2b` so no laboratorio `k2b`, extensao `wwp` so no laboratorio `wwp`.

## Onde olhar antes de editar

- instancias do pattern no dossie
- `Events` ou pontos de extensao documentados
- capas de menu, notificacao e UI do K2B
- o que o XPZ mostra sobre a origem do objeto

## Sinais de risco

- editar diretamente objeto gerado
- misturar custom com gerado sem registrar a razao
- perder o vinculo com o pattern base
- assumir que qualquer artefato com nome de framework pode ser editado do mesmo jeito

## Uso pratico

Se a customizacao pode ser feita sem desligar o pattern, prefira isso.
Se o ajuste exige sair do pattern, documente a ruptura explicitamente e mantenha o motivo visivel.
Se houver duvida sobre qual pattern esta no controle, volte ao selector do v07 antes de editar qualquer coisa.

