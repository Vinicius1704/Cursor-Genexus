---
id: v07-procedures-e-apis
titulo: Procedures e APIs
data_referencia: 2026-04-08
snapshot: ExternalProject + ExternalProject
escopo: criterios para Procedures batch, regra de negocio e API
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 02-transactions-e-bc.md
  - 04-data-providers-sdts-e-telas.md
  - ../v08-trilha-k2btools/01-k2b-authoring.md
tags:
  - procedure
  - api
  - generic-gx
---

# Procedures e APIs

## Leitura executiva

`Procedure` resolve calculo, batch, regra de negocio e orquestracao. `API` e um contrato de exposicao; em GeneXus ela costuma se apoiar em `Procedure`, `BC`, `SDT` e regras de seguranca.

## Receita de criacao

1. Defina se a rotina e batch, regra, facade de API ou integracao.
2. Isole entrada e saida com variaveis/SDTs antes de pensar em UI.
3. Use `BC` quando a API precisar persistir com validacao padrao.
4. Prenda seguranca e contexto fora da regra central sempre que possivel.

## Quando usar / quando nao usar

- Use `Procedure` para processos fechados e reutilizaveis.
- Use `API` quando houver contrato externo, serializacao e versionamento.
- Nao confunda `Procedure` de pattern com regra de negocio autoral.

## Exemplares reais do ExternalProject e ExternalProject

- `ExternalProject`: `prAPIClienteEmpresaCRUD`, `APIAtulizaClienteEmpresas`.
- `ExternalProject`: `WhatsAppAPI`, `FaleConoscoAPI`.

## Leitura cruzada com fontes externas

- GeneXus oficial define a categoria `Procedure`.
- As trilhas `k2b` e `wwp` podem chamar essas rotinas, mas nao substituem a arquitetura da `Procedure`.

## Riscos e limites

- APIs coladas em objetos de tela ficam dificeis de testar.
- Procedures que conhecem demais o pattern viram codigo fragil a regeneracao.

## Uso pratico

- Se o nome comeca com `pr` ou termina com `API`, valide aqui primeiro qual o papel real do objeto.
