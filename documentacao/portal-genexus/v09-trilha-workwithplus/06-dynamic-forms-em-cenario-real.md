---
id: v09-wwp-dynamic-forms-cenario-real
titulo: Dynamic Forms em cenario real
data_referencia: 2026-04-08
snapshot: C:\\KBs\\ExternalProject
escopo: definicao, instancia, validacao e renderizacao de forms dinamicos WWP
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
  - 02-wwp-prompts-e-dynamic-forms.md
  - 03-workwiths-de-negocio-e-filtros.md
  - 05-apis-rest-e-integracoes.md
  - 07-base-objects-notificacoes-e-colaboracao.md
tags:
  - dynamic-forms
  - wizard
  - validation
  - workwithplus
  - externalproject
---

# Dynamic Forms em cenario real

## Leitura executiva

`ExternalProject` e particularmente rico em `Dynamic Forms`. Nao se trata de um ou dois objetos de apoio, mas de uma cadeia completa com definicao, instancia, validacao, wizard e helpers para elementos de formulario.

Essa e uma das areas onde a trilha `wwp` mais precisa ser lida com cuidado, porque a semantica de `WorkWithPlus.DynamicForms` e propria do pattern. Tentar traduzir isso para um raciocinio de `k2b` so cria ruido.

## Evidencias ExternalProject

- `WorkWithPlus.DynamicForms.WWP_Form`
- `WorkWithPlus.DynamicForms.WWP_Form_BC`
- `WorkWithPlus.DynamicForms.WWP_FormInstance`
- `WorkWithPlus.DynamicForms.WWP_FormInstance_BC`
- `WorkWithPlus.DynamicForms.WWP_FormWW`
- `WorkWithPlus.DynamicForms.WWP_FormInstanceWW`
- `WorkWithPlus.DynamicForms.WWP_CreateDynamicForm`
- `WorkWithPlus.DynamicForms.WWP_CreateDynamicValidations`
- `WorkWithPlus.DynamicForms.WWP_DF_LoadFormDefinition`
- `WorkWithPlus.DynamicForms.WWP_DF_SaveFormDefinition`
- `WorkWithPlus.DynamicForms.WWP_DF_LoadFormInstance`
- `WorkWithPlus.DynamicForms.WWP_DF_SaveFormInstance`
- `WorkWithPlus.DynamicForms.WWP_DF_ValidateInstance`
- `WorkWithPlus.DynamicForms.WWP_DF_Report`
- `WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC`
- `WorkWithPlus.DynamicForms.WWP_DF_DynamicSuggest_WC`
- `WorkWithPlus.DynamicForms.WWP_DF_DynamicComboBox_WC`
- `WorkWithPlus.DynamicForms.WWP_DF_AddElement`
- `WorkWithPlus.DynamicForms.WWP_DF_Export`
- `WorkWithPlus.DynamicForms.WWP_FormWWGetFilterData`
- `WorkWithPlus.DynamicForms.WWP_FormInstanceWWGetFilterData`

O volume e a variedade desses objetos mostram que Dynamic Forms em `ExternalProject` e uma superficie operacional completa, nao um experimento lateral.

## Como o fluxo funciona

A definicao do formulario vive em `WWP_Form` e `WWP_Form_BC`. A instanciacao e o uso em runtime aparecem em `WWP_FormInstance` e `WWP_FormInstance_BC`.

`WWP_DF_LoadFormDefinition` e `WWP_DF_SaveFormDefinition` cuidam da definicao. `WWP_DF_LoadFormInstance` e `WWP_DF_SaveFormInstance` tratam da instancia. `WWP_DF_ValidateInstance` fecha o circuito de consistencia.

`WWP_DF_Wizard_WC` ajuda a guiar a montagem do formulario, enquanto os widgets de `DynamicSuggest` e `DynamicComboBox` mostram que o pattern tem suas proprias pecas de UX e nao depende de controles custom soltos.

## Cenario real de uso

Quando o processo de negocio muda com frequencia, Dynamic Forms reduz retrabalho porque o contrato do formulario passa a ser modelado como dados e estrutura. Isso e muito util para formularios que precisam crescer em passos, containers e validacoes sem recriar a tela do zero a cada mudanca.

`WWP_FormWWGetFilterData` e `WWP_FormInstanceWWGetFilterData` mostram que ate a busca dessas entidades usa o ecossistema WWP, e `WWP_DF_Report` mostra que a saida analitica tambem faz parte do pacote.

## Receita de autoria

1. Modele a definicao antes da instancia.
2. Crie os elementos e as validacoes no fluxo WWP, nao em tela artesanal.
3. Separe wizard, renderizacao e persistencia.
4. Trate a instancia como dado de negocio, nao como uma copia da tela.
5. Use os helpers de `DynamicSuggest`, `DynamicComboBox` e report quando eles ja existirem no pattern.

Se a tarefa for "um formulario que precisa mudar sem reescrever a UX inteira", Dynamic Forms e a escolha natural desta trilha.

## Leitura cruzada com fontes oficiais

- [WorkWithPlus for Web - Toc](https://docs.workwithplus.com/web)
- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/servlet/com.wiki.wwpbaseobjects.home)
- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/web)

As fontes oficiais mostram que Dynamic Forms faz parte do conjunto de funcionalidades centrais do WorkWithPlus for Web, e nao de uma extensao improvisada do projeto.

## Riscos e limites

- Nao usar `Dynamic Forms` como desculpa para esconder modelagem ruim.
- Nao misturar definicao, instancia e view numa unica rotina.
- Nao tratar o wizard como um detalhe visual isolado.
- Nao importar semantica de `k2b` para o fluxo de formularios dinamicos.

## Uso pratico

Use este capitulo quando a conversa for sobre formulario evolutivo, etapa de wizard, validacao dinamica, composicao de elemento ou persistencia de instancias. Se o formulario precisar "nascer e crescer" dentro do runtime, e aqui que a trilha responde.
