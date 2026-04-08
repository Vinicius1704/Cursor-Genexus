---
id: v07-validacao-build-e-gxtest
titulo: Validacao, build e GXtest
data_referencia: 2026-04-08
snapshot: instalacoes locais K2B e WWP
escopo: criterio minimo de confiabilidade executavel para autoria
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: sinal forte
relacionados:
  - README.md
  - 01-stack-selector-e-perfis.md
  - ../v08-trilha-k2btools/README.md
  - ../v09-trilha-workwithplus/README.md
tags:
  - validacao
  - gxtest
  - laboratorio
  - generic-gx
---

# Validacao, build e GXtest

## Leitura executiva

O projeto considera confiavel apenas o aprendizado que deixa rastro verificavel. Em autoria GeneXus isso significa, no minimo, declarar a instalacao correta, o laboratorio correto e o metodo de validacao.

## Receita de validacao

1. Confirme a instalacao com `python utilitarios/verificar_perfis_genexus.py --json`.
2. Registre o stack do laboratorio.
3. Escolha um criterio objetivo:
   - abertura/geracao no laboratorio correto
   - validacao por smoke check
   - teste com `GXtest` quando couber
4. Nunca valide `k2b` na instalacao `wwp`, nem o contrario.

## Quando usar / quando nao usar

- Use sempre antes de declarar que um fluxo de autoria esta pronto.
- Nao use validacao de um stack para justificar receita do outro.

## Exemplares reais do ExternalProject e ExternalProject

- `ExternalProject` referencia a instalacao `Genexus U14 K2B Tools`.
- `ExternalProject` referencia `GeneXus18`.

## Leitura cruzada com fontes externas

- `GXtest` e um apoio de automacao, nao substituto de criterio arquitetural.
- A documentacao oficial de GeneXus continua sendo a base normativa do que testar.

## Riscos e limites

- Nem todo fluxo de GeneXus e automatizavel por CLI pura.
- Quando isso acontecer, o projeto exige checklist manual fechado e evidencias locais.

## Uso pratico

- Use este capitulo como gate final antes de publicar uma receita nova na academia.
