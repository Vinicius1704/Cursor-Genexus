---
id: v03-workwithplus
titulo: WorkWithPlus no ExternalProject
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: leitura da camada WorkWithPlus e de seus limites
tipo: capitulo
stack_profile: generic
frameworks:
  - workwithplus
fontes_principais:
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-06-externalproject-erp-xpz-dossie.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 04-gerado-vs-customizado.md
tags:
  - workwithplus
  - wwp
  - prompt
  - security
---

# WorkWithPlus

## Leitura executiva

WorkWithPlus aparece no ExternalProject principalmente como camada de navegacao, listagens, relatorios e padroes de experiencia. O portal o trata como complemento de produtividade e apresentacao, nao como substituto do negocio.

## Leitura cruzada com fontes oficiais

- Documentation center: `https://docs.workwithplus.com/wiki?4674%2CDocumentationCenterWelcomeText%2C=`
- Security: `https://docs.workwithplus.com/com.wiki.wiki?1060,Security=`
- Filter Prompt: `https://docs.workwithplus.com/com.wiki.wiki?646,,=`
- GAM Backend Packaged: `https://docs.workwithplus.com/wiki?4586,GAM+Backend+Packaged,Article=`
- Add menu items: `https://docs.workwithplus.com/wiki?2182=`

## Fatos observaveis na KB

- `WWPedido`, `ExportWWPedido` e `ReportWWPedido` aparecem na navegacao.
- Existem varios objetos `WW*` e `WWMenu*`.
- A convivencia com K2B e GAM indica que as telas WWP nao devem ser lidas isoladamente.

## Uso pratico

Leia este capitulo quando a pergunta for sobre:

- navegacao padrao em listas e consultas
- prompts para selecao de registros
- seguranca em objetos gerados
- backend empacotado e limites de customizacao

