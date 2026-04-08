---
id: portal-genexus-v06-04
titulo: Heuristicas e Tabelas Rapidas
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: atalhos de uso e heuristicas de leitura
tipo: apendice
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-07-external-project-kb-inspecao.md
  - ../../analises/2026-04-07-external-project-kb-readonly-dossie.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - 01-catalogo-fontes.md
  - 02-glossario.md
  - 03-faq.md
  - ../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md
tags:
  - heuristica
  - tabela-rapida
---

# Heuristicas e Tabelas Rapidas

## Leitura executiva

Este capitulo resume atalhos de classificacao e acao. Ele nao substitui a evidencia local, mas ajuda a iniciar a leitura certa com menos atrito.
No catalogo forte de `XPZ`, essas heuristicas servem como triagem, nao como prova final: o que decide mesmo e a evidencia do objeto, o tipo declarado e o papel de framework.

## Heuristicas

- Se o nome e o caminho parecem framework, classifique como framework ate ver o contrario.
- Se o comportamento parece negocio mas usa trilha K2B ou WWP, trate como hibrido.
- Se a pergunta e sobre seguranca ou menu, comece no GAM e no K2B juntos.
- Se a pergunta e sobre extensao segura, procure o ponto documentado pelo framework antes de editar qualquer coisa.
- Se a KB mostrar `WorkWithPlusDS` e `WWPBaseObjects*`, trate a superficie como `wwp`.
- Se a KB mostrar `AriesCustom` e `K2BTools Active`, trate a superficie como `k2b`.
- Se a decisao envolver criacao, escolha o stack antes do objeto.
- Se estiver em `XPZ`, distinga sempre `tipo declarado`, `familia semantica`, `papel de framework` e `capacidade de mutacao`.
- `API*` no nome nao basta para `api`; faca o extrator provar que a fonte e de servico.
- `menu` no nome nao basta para `menu_or_pattern`; confirme a trilha com fonte, namespace e papel.
- `Procedure`, `Transaction`, `Data Provider`, `Web Panel`, `Web Master Panel`, `SDT` e `Domain` continuam sendo familias GeneXus base mesmo quando coexistem com framework.

## Tabela rapida de acao

| Sintoma | Acao inicial |
| --- | --- |
| menu nao aparece | `nav_objs.xml` + `model.ini` + dossie |
| permissao duvidosa | GAM + K2B + dossie |
| objeto parece gerado | classificar pela familia antes de abrir o XPZ |
| objeto de carga | XPZ + KB + utilitario read-only |
| duvida sobre fonte | v06 + docs oficiais |
| catalogo precisa de confianca | procure `classification`, `semantic_profile` e `framework_profile` no `XPZ` |

## Regra final

Se a pergunta pode ser respondida com a trilha mais curta e segura, nao abra camadas desnecessarias.
O portal existe para reduzir retrabalho, nao para aumentar a superficie de leitura.

## Uso pratico

- Use estas heuristicas como primeira triagem, nao como conclusao automatica.
- Quando a resposta depender de ownership ou pattern, volte ao v03 antes de fechar a analise.

