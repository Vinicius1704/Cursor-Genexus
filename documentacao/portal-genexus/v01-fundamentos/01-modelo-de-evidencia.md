---
id: v01-modelo-de-evidencia
titulo: Modelo de evidencia para estudo read-only da KB
data_referencia: 2026-04-07
snapshot: C:\\KBs\\ExternalProject
escopo: classificacao de evidencias e niveis de confianca
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../../analises/2026-04-07-externalproject-erp-kb-inspecao.md
  - ../../analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md
  - ../../guias/genexus-kb-readonly-playbook.md
confianca_maxima: confirmado
relacionados:
  - README.md
  - 02-leitura-dos-arquivos-base.md
tags:
  - evidencia
  - confianca
  - confirmado
  - sinal-forte
---

# Modelo de evidencia

## Leitura executiva

O portal separa o que foi visto na KB do que foi inferido a partir de padroes GeneXus, K2BTools e WorkWithPlus. Isso evita a armadilha comum de transformar um sinal forte em certeza operacional.

O criterio central e: se a fonte local confirma, o texto chama de `confirmado`; se a fonte local sugere e a documentacao externa reforca, o texto chama de `sinal forte`; se o sinal existe mas ainda e fraco, o texto nao fecha conclusao.

## Fatos observaveis

- `model.ini` revela configuracao da KB, recursos e varias preferencias do ambiente.
- `nav_objs.xml` mostra nomes de navegacao e a superficie mais acessivel para triagem rapida.
- `iar_objs.xml` ajuda a cruzar a leitura quando a navegaÃ§Ã£o nao basta.
- `knowledgebase.connection` confirma como a KB se conecta ao ambiente e ao data store.
- `UserControls` e `CSSLibraries` indicam extensoes e suporte visual.

## Regras de classificacao

| Nivel | Quando usar | Exemplo |
| --- | --- | --- |
| `confirmado` | A fonte local mostra de forma direta | `K2BToolsStatus=Active` |
| `sinal forte` | A fonte local sugere e a documentacao externa reforca | layout Aries com menu vertical |
| `sinal fraco` | Ha indicio, mas ainda falta cruzamento | um objeto com nome de framework dentro de um caminho ambÃ­guo |
| `desconhecido` | Nao ha base suficiente | ausencia de index ou arquivo base |

## Leituras erradas que este volume evita

- Concluir regra de negocio pelo nome do objeto.
- Concluir uso em producao apenas porque existe um artefato gerado.
- Misturar observacao local com recomendacao oficial sem separar origem.
- Assumir que um objeto de framework pode ser editado livremente.

## Uso pratico

Sempre escreva a conclusao final em duas camadas:

1. O que foi confirmado.
2. O que e interpretacao com nivel de confianca.

Esse simples corte melhora a confiabilidade do portal inteiro.

