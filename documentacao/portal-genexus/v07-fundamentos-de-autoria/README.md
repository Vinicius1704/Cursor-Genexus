---
id: v07-fundamentos-de-autoria
titulo: Fundamentos de Autoria GeneXus
data_referencia: 2026-04-08
snapshot: ExternalProject + ExternalProject
escopo: base neutra para criar objetos GeneXus sem misturar stacks
tipo: volume
stack_profile: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../guias/genexus-kb-readonly-playbook.md
  - ../v03-frameworks-e-padroes/README.md
confianca_maxima: confirmado
relacionados:
  - ../README.md
  - 01-stack-selector-e-perfis.md
  - 02-transactions-e-bc.md
  - 03-procedures-e-apis.md
  - 04-data-providers-sdts-e-telas.md
  - 05-validacao-build-e-gxtest.md
  - 06-laboratorios-generic-e-segregacao.md
  - ../v08-trilha-k2btools/README.md
  - ../v09-trilha-workwithplus/README.md
tags:
  - autoria
  - stack-selector
  - generic-gx
---

# Volume 7 - Fundamentos de autoria

## Leitura executiva

Este volume e a porta de entrada para qualquer tarefa de criacao em GeneXus. Ele cobre o que e neutro de GeneXus, ensina como escolher o stack correto e fixa a regra dura do projeto: `K2BTools` e `WorkWithPlus` jamais entram na mesma receita.

## Perfis de stack

- `generic`: conceito neutro de GeneXus, sem assumir pattern.
- `k2b`: autoria ancorada em `ExternalProject` e na instalacao `C:\Program Files (x86)\Genexus U14 K2B Tools`.
- `wwp`: autoria ancorada em `ExternalProject` e na instalacao `C:\Program Files (x86)\GeneXus\GeneXus18`.

## Capitulos

1. [Stack selector e perfis](01-stack-selector-e-perfis.md)
2. [Transactions e Business Components](02-transactions-e-bc.md)
3. [Procedures e APIs](03-procedures-e-apis.md)
4. [Data Providers, SDTs e telas](04-data-providers-sdts-e-telas.md)
5. [Validacao, build e GXtest](05-validacao-build-e-gxtest.md)
6. [Laboratorios generic e segregacao](06-laboratorios-generic-e-segregacao.md)

## Uso pratico

- Se voce ainda nao sabe se a tarefa pede `k2b` ou `wwp`, comece aqui.
- Se a escolha do objeto estiver clara, use este volume para decidir entre `Transaction`, `Procedure`, `Data Provider`, `SDT`, `API` ou tela.
- Se a tarefa precisar de pratica sem pattern, use o laboratorio generic antes de cair na trilha especializada.
- Depois da decisao, desca para a trilha especifica em v08 ou v09.
