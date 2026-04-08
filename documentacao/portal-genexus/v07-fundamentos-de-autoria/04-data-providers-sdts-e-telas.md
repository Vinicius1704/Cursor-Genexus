---
id: v07-data-providers-sdts-e-telas
titulo: Data Providers, SDTs e telas
data_referencia: 2026-04-08
snapshot: ExternalProject + ExternalProject
escopo: escolha entre carga, contrato de dados e superficie de tela
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - k2btools
  - workwithplus
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 03-procedures-e-apis.md
  - ../v08-trilha-k2btools/01-k2b-authoring.md
  - ../v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md
tags:
  - data-provider
  - sdt
  - tela
  - generic-gx
---

# Data Providers, SDTs e telas

## Leitura executiva

Use `Data Provider` para montar estrutura de dados e cargas. Use `SDT` para contrato interno/externo. Use tela apenas quando houver interacao humana real; e so depois escolha se a superficie sera `k2b`, `wwp` ou custom.

## Receita de criacao

1. Pergunte se a necessidade e dados, interacao ou ambos.
2. Se for dados estruturados, comece por `SDT` + `Data Provider`.
3. Se for tela, defina antes se a base e neutra, `k2b` ou `wwp`.

## Quando usar / quando nao usar

- `Data Provider`: carga, serializacao, estrutura composta.
- `SDT`: contrato e desacoplamento.
- Tela custom: quando o fluxo nao cabe em pattern.
- Tela com pattern: quando produtividade e consistencia sao prioridade e a trilha do stack esta confirmada.

## Exemplares reais do ExternalProject e ExternalProject

- `ExternalProject`: `GenericLoadRoutine` como referencia de carga orientada a estrutura.
- `ExternalProject`: `WorkWithPlus.DynamicForms.*`, `PessoaWW`, `SolicitacaoServicoWW`.

## Leitura cruzada com fontes externas

- GeneXus oficial sobre `Data Provider property`.
- WorkWithPlus documenta `Filter Prompt` e `Working without base table`.
- K2B entra como pattern de superficie, nao como substituto do `Data Provider`.

## Riscos e limites

- Misturar carga, regra e UI no mesmo objeto piora a reutilizacao.
- Em `wwp`, `DynamicForms` tem semantica propria e precisa ficar na trilha correta.

## Uso pratico

- Se a duvida for entre `GenericLoadRoutine`, `Data Provider` e uma tela de administracao, comece separando dado de interacao.
