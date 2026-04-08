# Cursor-Genexus

Workspace read-only para estudo, documentacao e analise de KBs e XPZs GeneXus, com portal tecnico em PT-BR, utilitarios de inspecao, skills operacionais e base de referencia sobre GeneXus, GAM, K2BTools e WorkWithPlus. Usa o ExternalProject como caso real para consolidar conhecimento sem alterar a fonte original, com foco em estudo seguro e reutilizacao.

## Visao geral

Este repositorio organiza um pacote de aprendizado para GeneXus centrado em tres camadas:

- documentacao enciclopedica em PT-BR
- utilitarios Python para leitura e triagem read-only
- skills operacionais para orientar analise futura

O diretorio `C:\KBs\ExternalProject` e tratado como fonte somente leitura. Toda escrita acontece apenas dentro deste workspace.

## Estrutura principal

- [documentacao/portal-genexus/README.md](documentacao/portal-genexus/README.md)
  - porta de entrada do portal enciclopedico
- [documentacao/analises/](documentacao/analises)
  - dossies, relatorios e inventarios consolidados
- [documentacao/guias/](documentacao/guias)
  - playbooks e metodo de trabalho
- [documentacao/referencias/](documentacao/referencias)
  - mapa de fontes oficiais e comunitarias
- [habilidades-em-preparacao/](habilidades-em-preparacao)
  - skills para GeneXus, KB read-only, menu/permissoes e XPZ
- [utilitarios/](utilitarios)
  - CLIs e bibliotecas locais para inspecao e automacao
- [testes/](testes)
  - testes automatizados dos utilitarios read-only

## Comece aqui

1. Leia o portal central:
   - [documentacao/portal-genexus/README.md](documentacao/portal-genexus/README.md)
2. Para contexto rapido do caso real:
   - [documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md](documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md)
   - [documentacao/analises/2026-04-06-externalproject-erp-xpz-dossie.md](documentacao/analises/2026-04-06-externalproject-erp-xpz-dossie.md)
3. Para fluxo de leitura seguro:
   - [documentacao/guias/genexus-kb-readonly-playbook.md](documentacao/guias/genexus-kb-readonly-playbook.md)

## Utilitarios principais

Todos os scripts atuais usam apenas a biblioteca padrao do Python.

```powershell
python utilitarios/inspect_genexus_kb.py "C:\KBs\ExternalProject"
python utilitarios/search_nav_objects.py "C:\KBs\ExternalProject" --query "WWPedido" --kind wwp --json
python utilitarios/inspect_xpz.py "c:\caminho\arquivo.xpz"
python utilitarios/analyze_externalproject_erp_xpz.py "c:\caminho\ExternalProjectErp.xpz"
```

## Verificacao

```powershell
python -m unittest testes.test_kb_readonly_tools -v
```

## Ultimas melhorias

O pacote mais recente endureceu a base apos a rodada de code review:

- parser de `model.ini` mais confiavel para associar `MODEL` e `DataStores`
- leitura de XPZ com suporte a encoding declarado no XML
- wrappers da skill `genexus-xpz-dadoscarga` alinhados com os scripts canonicos da raiz
- contrato editorial do portal padronizado e coberto por testes de regressao

Resumo desta rodada:
- [CHANGELOG.md](CHANGELOG.md)

## Regras importantes

- nao escreva em `C:\KBs\ExternalProject`
- use o workspace atual como unica area de saida
- separe fatos, inferencias e limites
- privilegie fontes oficiais para GeneXus, GAM, K2BTools e WorkWithPlus

## GitHub e artefatos

O repositorio versiona documentacao, skills, utilitarios, testes e artefatos de referencia selecionados.
Saidas geradas localmente, temporarios e exports mutaveis ficam ignorados por padrao no Git.
