---
id: portal-genexus-v04-02
titulo: Matrizes Operacionais
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: matrizes de decisao para leitura e diagnostico
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../guias/genexus-kb-readonly-playbook.md
  - ../../referencias/genexus-k2b-wwp-gam-fontes.md
  - ../../../utilitarios/inspect_genexus_kb.py
  - ../../../utilitarios/search_nav_objects.py
confianca_maxima: confirmado
relacionados:
  - 01-ponto-de-partida.md
  - 03-troubleshooting.md
  - ../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md
  - ../v08-trilha-k2btools/README.md
  - ../v09-trilha-workwithplus/README.md
tags:
  - matriz
  - diagnostico
  - decisao
---

# Matrizes Operacionais

## Leitura executiva

Este capitulo concentra as matrizes de decisao do portal. Ele existe para reduzir idas e vindas entre KB, XPZ, utilitarios e documentacao oficial quando a pergunta pratica e "qual fonte abre primeiro?".

## KB vs XPZ vs documentacao oficial

| Pergunta | KB local | XPZ | Docs oficiais |
| --- | --- | --- | --- |
| Tema, security, data store, recursos | Melhor fonte | Nao e a primeira escolha | Ajuda a interpretar o sinal |
| Estrutura de objeto e familia | Sinais fortes via `nav_objs.xml` | Complementa o export | Nao confirma a instancia local |
| Comportamento gerado pelo framework | Indicios locais e de nomes | Pode revelar fonte interna | Define a regra esperada |
| Decisao de extensao | Ajuda a localizar o ponto | Mostra o objeto fonte | Diz o limite correto do padrao |

## Generic vs K2B vs WWP

| Sinal principal | Trilha recomendada | Nao misturar com |
| --- | --- | --- |
| sem pattern confirmado | `generic` | receitas especificas de stack |
| `AriesCustom`, `K2BTools Active`, `K2BFSG*`, `K2BListAll*` | `k2b` | instalacao `GeneXus18` com WWP |
| `WorkWithPlusDS`, `WWPBaseObjects*`, `DynamicForms*`, `GAMWW*` | `wwp` | instalacao `Genexus U14 K2B Tools` |

## Gerado vs customizado

| Sinal | Leitura | Confianca |
| --- | --- | --- |
| `K2B*`, `GAM*`, `WW*` padronizados | tendencia a framework | sinal forte |
| nome de negocio com `K2B` no caminho | pode ser custom sobre padrao | sinal fraco a forte, conforme contexto |
| objeto sem familias e fora dos namespaces conhecidos | custom | confirmado por exclusao |
| pasta ou arquivo de instancia gerada | gerado, mas pode ter extensao | confirmado apenas para a instancia |

## Menu / permissao / GAM / K2B

| Sinal local | O que sugere | Observacao |
| --- | --- | --- |
| `K2BFSG.FastStartGAMMenuLoader` | menu inicial carregado por K2B e GAM | olhar junto com `K2BListAllMenusInitializations` |
| `K2BListAllStaticMenus` | menu estatico da plataforma | costuma ser parte da orquestracao |
| `prCRUDGAMMenu` | integracao de permissao/menu custom | geralmente e ponto de adaptacao |
| `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu` | ponte entre GAM e menu K2B | indica convivencia entre estruturas |
| `MenuGeneral`, `Menu`, `EntityManagerMenu` | custom com participacao de padrao | precisa leitura de contexto para fechar a conclusao |

## Skill / utilitario / leitura manual

| Precisa de... | Use primeiro | Use depois |
| --- | --- | --- |
| resumo rapido da KB | `inspect_genexus_kb.py` | dossie |
| busca por objeto em navegacao | `search_nav_objects.py` | leitura manual do arquivo alvo |
| rastreio de export XPZ | `inspect_xpz.py` | `analyze_externalproject_erp_xpz.py` |
| resposta explicativa com contexto | leitura manual dos dossies | docs oficiais |
| decisao de extensao ou manutencao | skill + portal | verificacao no XPZ ou KB |
| escolha de stack | `catalogar_objetos_autoria.py` + v07 | v08 ou v09 |

## Regra de ouro

Se uma pergunta pode ser respondida por um utilitario read-only, use o utilitario antes de abrir o KB manualmente.
Se a pergunta depende do significado do padrao, use a doc oficial para fechar a interpretacao.

## Uso pratico

- Use estas matrizes quando a escolha da fonte ou da trilha de investigacao ainda nao estiver clara.
- Combine este capitulo com o v05 quando a pergunta vier em formato de caso real.

