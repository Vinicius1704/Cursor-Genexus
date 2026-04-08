---
id: portal-genexus-v04
titulo: Operacao e Diagnostico
data_referencia: 2026-04-07
snapshot: ExternalProject
escopo: leitura operacional, decisao e troubleshooting
tipo: volume
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../guias/genexus-kb-readonly-playbook.md
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
confianca_maxima: confirmado
relacionados:
  - 01-ponto-de-partida.md
  - 02-matrizes-operacionais.md
  - 03-troubleshooting.md
  - ../v07-fundamentos-de-autoria/README.md
  - ../v08-trilha-k2btools/README.md
  - ../v09-trilha-workwithplus/README.md
tags:
  - operacao
  - diagnostico
  - kb-readonly
---

# Volume 4 - Operacao e Diagnostico

## Leitura executiva

Este volume responde a pergunta pratica: o que olhar primeiro quando a KB pede diagnostico, decisao ou comparacao entre fontes.
Ele transforma os sinais do ExternalProject em rotas de leitura e em matrizes de decisao.

## O que este volume cobre

- ponto de partida para qualquer investigacao
- matrices para escolher entre KB, XPZ, docs oficiais, utilitario ou leitura manual
- comparacao de sinais entre gerado e customizado
- sintomas comuns de menu, permissao, GAM, K2B e WWP
- limites do que o portal pode afirmar com confianca

## Capitulos

1. [Ponto de partida](01-ponto-de-partida.md)
2. [Matrizes operacionais](02-matrizes-operacionais.md)
3. [Troubleshooting](03-troubleshooting.md)

## Uso pratico

- Use `inspect_genexus_kb.py` quando a pergunta for sobre a KB como estrutura.
- Use `search_nav_objects.py` quando o problema for nome, familia ou caminho de navegacao.
- Use `inspect_xpz.py` quando o foco for o export do XPZ e sua superficie de objetos.
- Use o playbook quando a pergunta for "como ler sem mexer".
- Use `catalogar_objetos_autoria.py` e `montar_matriz_confianca.py` quando a pergunta for de autoria com separacao por stack.

