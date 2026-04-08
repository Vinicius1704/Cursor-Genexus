---
id: v09-wwp-workwiths-de-negocio-e-filtros
titulo: Work Withs de negocio e filtros
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: superficies WW custom, filtros, exportacao e buscas de negocio
tipo: capitulo
stack_profile: wwp
frameworks:
  - genexus
  - gam
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-08-externalproject-autoria-wwp.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 01-wwp-authoring.md
  - 02-wwp-prompts-e-dynamic-forms.md
  - 04-menu-perfil-e-gam-no-stack-wwp.md
  - 06-dynamic-forms-em-cenario-real.md
tags:
  - workwithplus
  - workwith
  - filtros
  - export
  - externalproject
---

# Work Withs de negocio e filtros

## Leitura executiva

No stack `wwp`, o `Work With` nao e apenas uma lista bonita. Ele e a superficie onde a regra de negocio aparece com filtro, busca, exportacao e acao de detalhe, tudo organizado por objetos gerados e por contratos claros de filtro.

Em `ExternalProject`, isso aparece com muita clareza em `PessoaWW` e `SolicitacaoServicoWW`, acompanhados por seus objetos de filtro e exportacao. O que se aprende aqui nao e "como desenhar uma tela", e sim como separar surface, consulta, exportacao e apoio de UX sem cair em receita de `k2b`.

## Evidencias ExternalProject

- `PessoaWW`
- `PessoaWWGetFilterData`
- `PessoaWWExport`
- `PessoaWWExportReport`
- `SolicitacaoServicoWW`
- `SolicitacaoServicoWWGetFilterData`
- `SolicitacaoServicoWWExportReport`
- `WWPBaseObjects.WWP_SearchWC`
- `WWPBaseObjects.ManageFilters`
- `WWPBaseObjects.SaveFilterAs`
- `WWPBaseObjects.ExportOptions`
- `WorkWithPlus.DynamicForms.WWP_FormWWGetFilterData`
- `WorkWithPlus.DynamicForms.WWP_FormInstanceWWGetFilterData`

Esses nomes estao no catalogo de navegacao da KB e no dossie de autoria WWP de `ExternalProject`, o que confirma que os objetos de busca, filtro e exportacao fazem parte da trilha real, nao de uma abstracao teorica.

## Como ler a superficie

`PessoaWW` e `SolicitacaoServicoWW` devem ser lidos como objetos de negocio orientados a consulta. Os sufixos `GetFilterData` indicam a camada que monta os dados para a tela de filtro, enquanto `Export` e `ExportReport` mostram a saida orientada a lista e relatorio.

`WWP_SearchWC`, `ManageFilters` e `SaveFilterAs` nao sao "extras". Eles sao parte do fluxo normal do usuario WWP: buscar, refinar, salvar filtro e voltar depois ao mesmo recorte de dados.

`ExportOptions` mostra que exportar e uma decisao de UX e de padrao, nao uma gambiarra local no fim do objeto. Em WWP, exportacao e parte da experiencia da lista e deve ser tratada como tal.

## Receita de autoria

1. Defina o objeto de negocio principal e a pergunta que ele responde.
2. Se o uso for de lista com refinamento, crie a surface `WW` e o respectivo `GetFilterData`.
3. Se a lista precisa de exportacao, modele a saida junto com `Export` ou `ExportReport`.
4. Se o usuario precisa guardar o recorte, conecte `ManageFilters` e `SaveFilterAs`.
5. Se a experiencia exigir selecao de registro, use `Prompt`/`SearchWC` do ecossistema WWP em vez de codificar a selecao do zero.

Essa receita vale para o stack `wwp` apenas. Se o sinal da KB apontar para `k2b`, o capitulo correto e o volume 8, nao esta trilha.

## Leitura cruzada com fontes oficiais

- [WorkWithPlus for Web - Documentation Center](https://docs.workwithplus.com/servlet/com.wiki.wwpbaseobjects.home)
- [WorkWithPlus for Web - Toc](https://docs.workwithplus.com/web)
- [Filter Prompt](https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=)

As fontes oficiais confirmam dois pontos importantes: o ecossistema WWP organiza prompt, filtros e lista dentro de uma experiencia unica, e o prompt recomendado e o criado com WorkWithPlus, nao uma tela artesanal fora do pattern.

## Riscos e limites

- Nao trate `WW` como equivalente de `K2BTools.WorkWith`.
- Nao mova a semantica de filtro para `Procedure` quando o pattern ja oferece a superficie correta.
- Nao misture este fluxo com `Aries`, `K2BFSG` ou qualquer receita de `k2b`.
- Nao confunda a surface de exportacao com o contrato de integracao externa.

## Uso pratico

Use este capitulo quando a tarefa falar de listar dados, aplicar filtro, salvar busca, exportar resultado ou escolher um registro em um prompt WWP. Se a pergunta for "como o usuario encontra, refina e exporta?", este e o ponto de partida certo.
