---
id: portal-genexus-v04-01
titulo: Ponto de Partida para Leitura Operacional
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: ordem de leitura e base de evidencias
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../guias/genexus-kb-readonly-playbook.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../../utilitarios/inspect_genexus_kb.py
  - ../../../utilitarios/search_nav_objects.py
confianca_maxima: confirmado
relacionados:
  - 02-matrizes-operacionais.md
  - 03-troubleshooting.md
tags:
  - evidencia
  - leitura-operacional
---

# Ponto de Partida

## Leitura executiva

Toda investigacao no ExternalProject deve comecar pela mesma sequencia: `model.ini`, `knowledgebase.connection`, `nav_objs.xml`, `iar_objs.xml`, `UserControls`, `CSSLibraries`, e depois o espelho de objetos gerados ou exportados. Isso evita conclusoes apressadas e deixa claro o que veio do ambiente e o que veio de um objeto especifico.

## Sequencia recomendada

1. Leia `model.ini` para confirmar versao, tema, security e recursos K2B/GAM.
2. Rode `inspect_genexus_kb.py` para obter um resumo estruturado.
3. Use `search_nav_objects.py` para responder perguntas de cobertura e familia.
4. Leia o dossie da KB para interpretar os sinais encontrados.
5. Volte ao XPZ apenas quando a resposta depender do conteudo interno do export.

## O que costuma ser confirmado cedo

- `IntegratedSecurityLevel=SecurityHigh`
- `PWFEnableGamRolesSynchronization=Yes`
- `K2BToolsStatus=Active` ou a variacao `Inactive` em blocos diferentes da configuracao
- `Theme=AriesCustom`
- `K2BTools.DesignSystems.Aries.MasterPage1_VerticalMenu`
- `GAM` como data store
- `UserControls` com `data001`

## O que ainda pede cautela

- nomes de objetos com cara de framework podem ser customizados
- objetos `WW*` podem ser WorkWithPlus, mas ainda precisam de contexto
- um sinal de `K2B` no nome nao prova que o objeto esteja ativo em producao
- uma referencia em `nav_objs.xml` nao prova que o comportamento final seja o esperado

## Quando parar a leitura

- Se a analise ja permitiu classificar a familia do objeto.
- Se o restante da resposta depende de fonte oficial ou de leitura no XPZ.
- Se as evidencias locais estao contradizendo uma conclusao anterior.

## Uso pratico

- Use este capitulo como checklist curto antes de abrir qualquer leitura mais profunda da KB.
- Se a decisao principal ainda estiver ambigua, siga para as matrizes operacionais.

