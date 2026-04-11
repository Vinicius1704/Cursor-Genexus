---
id: portal-genexus-v05-03
titulo: Customizacao Sem Quebrar Pattern
data_referencia: 2026-04-11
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
  - ../../analises/2026-04-07-external-project-kb-readonly-dossie.md
  - ../../analises/2026-04-06-external-project-xpz-dossie.md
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

## Estudo de caso: ProdutoImagem com popup K2B e upload em Arquivo

Este estudo de caso registra um fluxo real analisado no workspace. Use-o como referencia de extensao segura, nao como receita universal para qualquer tela com upload.

Este caso fixa uma regra importante para superficies K2B que abrem em popup e dependem de `Arquivo`.

1. O botao `Novo` deve nascer do `Entity Services` ou do `Trn Form`, nao de navegacao manual fora do pattern.
2. Antes de abrir a `Transaction`, uma `Procedure` cria o registro pendente em `Arquivo`.
3. O popup recebe esse `ArquivoId` desde a abertura.
4. O `FileUpload` grava o binario e os metadados no mesmo `ArquivoId`.
5. A `Transaction` salva o vinculo em `ProdutoImagem` usando o `ArquivoId` ja existente.

## O que nao fazer nesse cenario

- nao editar o `Web Layout` gerado como se fosse o ponto autoral principal
- nao tentar mudar `ArquivoId` no meio do ciclo de `Save`
- nao apagar o `Arquivo` pendente para criar outro `ArquivoId` apos o upload
- nao escrever em banco a partir de `Events` da `Transaction` quando a logica deve viver em `Procedure`

## Checklist de diagnostico

- o popup esta sendo aberto pelo pattern correto do K2B?
- o `Arquivo` ja existe antes do `Salvar`?
- o `ArquivoId` passado para a `Transaction` e o mesmo que permanece apos o upload?
- a limpeza de cancelamento e exclusao esta em `Procedure`?
- o XPZ incremental contem os objetos de pattern e de backend alterados, sem `Knowledge Base`, `Version` ou `Environment Properties`?

