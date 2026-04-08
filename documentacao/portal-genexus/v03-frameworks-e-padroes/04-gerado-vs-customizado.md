---
id: v03-gerado-vs-customizado
titulo: Gerado vs customizado no ExternalProject
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: heuristicas para diferenciar padrao, extensao e customizacao
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-genexus-e-gam.md
  - 02-k2btools-e-aries.md
  - 03-workwithplus.md
tags:
  - gerado-vs-custom
  - extensao
  - heuristica
  - pattern
---

# Gerado vs customizado

## Leitura executiva

A pergunta mais importante em uma KB com frameworks fortes nao e "o que este objeto faz?", e sim "quem o controla?". Este capitulo ensina a separar objeto gerado, extensao segura e customizacao real.

## Heuristicas praticas

| Sinal | Leitura mais segura |
| --- | --- |
| Nome `K2B*` com caminho de `K2BTools` | Alto sinal de camada gerada ou estruturante |
| Nome `WW*`, `ExportWW*`, `ReportWW*` | Alto sinal de WorkWithPlus |
| Nome `GAM*` ou caminho relacionado a autenticacao/permissao | Alto sinal de identidade e acesso |
| Objeto `pr*` ou `API*` com dominio de negocio | Pode ser customizado mesmo que chame frameworks |
| Presenca em `nav_objs.xml` sem `K2B` ou `WWP` | Nao implica customizacao pura; precisa cruzar com caminho e contexto |

## Regras de extensao

- Se o objeto e gerado por padrao, preferir manter a geracao pelo padrao.
- Se o objeto e customizado, documentar o ponto de extensao antes de modificar.
- Se a tela e empacotada, a customizacao pode estar limitada ao que o fornecedor permite.
- Se o nome sugere negocio, nao assumir liberdade total sobre o desenho.

## Uso pratico

Este e o capitulo que o leitor deve usar antes de decidir se algo entra em um dossie tecnico, em uma analise de risco ou em uma futura mudanca de codigo.

