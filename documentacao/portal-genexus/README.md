---
id: portal-genexus-readonly
titulo: Portal Enciclopedico Read-Only para GeneXus, GAM, K2BTools e WorkWithPlus
data_referencia: 2026-04-08
snapshot: ExternalProject
escopo: portal central de consulta e estudo em PT-BR
tipo: portal
stack_profile: generic
frameworks:
  - genexus
  - gam
  - k2btools
  - workwithplus
fontes_principais:
  - ../guias/genexus-kb-readonly-playbook.md
  - ../analises/2026-04-07-external-project-kb-readonly-dossie.md
  - ../analises/2026-04-07-external-project-kb-inspecao.md
  - ../referencias/genexus-k2b-wwp-gam-fontes.md
confianca_maxima: confirmado
relacionados:
  - v01-fundamentos/README.md
  - v02-atlas-external-project/README.md
  - v03-frameworks-e-padroes/README.md
  - v04-operacao-e-diagnostico/README.md
  - v05-casos-guiados/README.md
  - v06-referencias-e-apendices/README.md
  - v07-fundamentos-de-autoria/README.md
  - v08-trilha-k2btools/README.md
  - v09-trilha-workwithplus/README.md
tags:
  - portal
  - kb-readonly
  - external-project
---

# Portal Enciclopedico Read-Only

## Leitura executiva

Este portal organiza o estudo do KB `ExternalProject` em modo somente leitura e separa o conteudo em volumes tematicos para servir tanto a humanos quanto a agentes.
Ele nao substitui os artefatos originais; ele cria uma camada de navegacao, decisao e referencia sobre o que ja foi medido, analisado e confirmado.

`ExternalProject` e `ExternalProject` sao os unicos identificadores publicos aceitos para os clientes estudados neste workspace. Os utilitarios locais que recebem `<kb_dir>` ou `--kb-dir` aceitam esses aliases diretamente e podem resolve-los por variavel de ambiente; a resolucao para diretorios reais locais deve permanecer privada e nunca aparecer em documentacao, stdout ou JSON publicado.

O foco aqui e operacional: decidir o que olhar, em que ordem, com qual ferramenta, e quando confiar em um sinal local, em uma fonte oficial ou em um caso da comunidade.
Na plataforma atual, o `KB` entra como fonte de leitura, catalogacao e suporte ao raciocinio. A superficie canonica para artefatos editaveis, criacao, mutacao e validacao continua sendo `XPZ`.
Nesta fase forte, o `KB` tambem pode ser projetado como `evidence_pack`, com candidatos a alvo, compatibilidade, limites explicitos e contexto de navegacao para preparar o trabalho em `XPZ`.

Leituras de auditoria e manutencao do proprio workspace ficam em `documentacao/analises/`, com destaque para `2026-04-08-auditoria-completa-do-repositorio.md`.
O contrato editorial e tecnico que agora governa skills, portal e catalogos fica em `documentacao/guias/plataforma-de-contratos-do-workspace.md`.
A nova camada universal de snapshot, catalogacao, planejamento, mutacao `XPZ-first` e validacao foi resumida em `documentacao/analises/2026-04-08-plataforma-universal-kb-xpz.md`.

## Regras do portal

- `C:\KBs\ExternalProject` continua intocavel para escrita.
- `C:\KBs\ExternalProject` continua intocavel para escrita.
- Todo o material novo vive no workspace atual.
- Cada pagina deve separar fato, inferencia e limite.
- A classificacao deve usar `confirmado`, `sinal forte`, `sinal fraco` ou `desconhecido`.
- As fontes externas ficam sempre separadas em `oficial`, `pratica validada` e `comunidade`.
- Toda orientacao de autoria deve declarar a trilha: `generic`, `k2b` ou `wwp`.
- `K2BTools` e `WorkWithPlus` nao devem ser misturados na mesma receita, laboratorio ou validacao.
- Toda skill em `habilidades-em-preparacao/` deve usar front matter contratual e secoes obrigatorias.
- O workspace deve permanecer validavel por `python utilitarios/validar_contratos_workspace.py --json`.
- Toda saida publica derivada do workspace deve preservar a anonimizacao com `ExternalProject` e `ExternalProject`.

## Mapa de leitura

1. Comece pelos fundamentos e pela disciplina de evidencias.
2. Passe pelo atlas do ExternalProject para entender o que esta na KB real.
3. Leia os volumes de framework para reconhecer padroes gerados e convencoes.
4. Use o v07 quando a pergunta for "como criar" e ainda nao houver stack definido.
5. Entre no v08 para a trilha `k2b` e no v09 para a trilha `wwp`.
6. Use a metade operacional quando precisar decidir, diagnosticar ou orientar uma acao.
7. Feche nos apendices quando precisar de fontes, glossario ou atalho de consulta.

## Rotas rapidas por tarefa

- Quero escolher a trilha certa: [v07 - Fundamentos de autoria](v07-fundamentos-de-autoria/README.md)
- Quero criar com K2BTools: [v08 - Trilha K2BTools](v08-trilha-k2btools/README.md)
- Quero criar com WorkWithPlus: [v09 - Trilha WorkWithPlus](v09-trilha-workwithplus/README.md)
- Quero validar se um objeto e `k2b`, `wwp` ou `generic`: [v03 - Frameworks e padroes](v03-frameworks-e-padroes/README.md)
- Quero decidir entre KB, XPZ e docs oficiais: [v05 - Casos guiados](v05-casos-guiados/README.md)

## Volumes existentes e novos

| Volume | Status | Foco | Entrada principal |
| --- | --- | --- | --- |
| v01 - Fundamentos | existente | metodo de leitura read-only | [Playbook de leitura](../guias/genexus-kb-readonly-playbook.md) |
| v02 - Atlas ExternalProject | existente | dossie e inspecao da KB | [Dossie](../analises/2026-04-07-external-project-kb-readonly-dossie.md) |
| v03 - Frameworks e padroes | existente | fontes e heuristicas base | [Catalogo de fontes](../referencias/genexus-k2b-wwp-gam-fontes.md) |
| v04 - Operacao e diagnostico | novo | matrizes e leitura operacional | [README do volume](v04-operacao-e-diagnostico/README.md) |
| v05 - Casos guiados | novo | cenarios prontos de decisao | [README do volume](v05-casos-guiados/README.md) |
| v06 - Referencias e apendices | novo | catalogo de fontes e atalho de consulta | [README do volume](v06-referencias-e-apendices/README.md) |
| v07 - Fundamentos de autoria | novo | base neutra de criacao e selecao de stack | [README do volume](v07-fundamentos-de-autoria/README.md) |
| v08 - Trilha K2BTools | novo | autoria e validacao em `ExternalProject` + K2B | [README do volume](v08-trilha-k2btools/README.md) |
| v09 - Trilha WorkWithPlus | novo | autoria e validacao em `ExternalProject` + WWP | [README do volume](v09-trilha-workwithplus/README.md) |

## Como este portal conversa com o restante do workspace

- Os dossies em `documentacao/analises/` sao o registro factual.
- Os guias em `documentacao/guias/` sao o metodo de trabalho.
- As referencias em `documentacao/referencias/` sao a ponte para fontes externas.
- O manifest canonico do corpus oficial fica em `documentacao/referencias/corpus-docs-oficiais-manifest.json`.
- Os utilitarios em `utilitarios/` produzem evidencias reproduziveis.
- `snapshot_genexus_input.py`, `catalogar_objetos_genexus.py`, `planejar_mudanca_genexus.py`, `aplicar_mudanca_xpz.py`, `validar_mudanca_genexus.py`, `comparar_snapshots_genexus.py`, `ingestar_docs_oficiais.py` e `buscar_docs_oficiais.py` formam a base da nova plataforma universal `KB/XPZ`.
- o planner da plataforma universal agora aceita `intent.json` e tambem pedido em linguagem natural, com bloqueio explicito de ambiguidade e justificativas rastreaveis
- a aplicacao `XPZ-first` agora devolve bundle completo com `output.xpz`, `rollback.xpz`, `bundle-manifest.json`, `diff.json`, `validation-report.json` e `certification-report.json`
- a saida editavel do fluxo `XPZ-first` deve permanecer dentro do workspace, preferencialmente em `artefatos/exportacoes/`, e o CLI agora bloqueia colisao entre `input`, `out` e `rollback`
- o diff da plataforma deixou de ser apenas estrutural e passou a expor delta semantico por familia e por papel de framework
- o corpus oficial local agora inclui `knowledge_packs`, filtros por `compatibility` e `framework_role` e validacao cruzada entre manifest canonico e projecoes humanas
- As skills em `habilidades-em-preparacao/` continuam como a camada de uso operacional, mesmo que o portal seja a porta de entrada humana.
- `utilitarios/validar_contratos_workspace.py` valida portal, skills e relacoes cruzadas.
- `utilitarios/exportar_catalogo_workspace.py` gera o catalogo normalizado para humanos e agentes.
- `artefatos/relatorios/` guarda saidas locais regeneraveis; apenas um subconjunto muito pequeno e versionado no Git.
- Mesmo quando uma saida local for versionada, ela deve permanecer sanitizada com os aliases publicos.

## Uso pratico

- Para entender o projeto rapido, leia primeiro o v04 e o v05.
- Para justificar uma conclusao, volte ao v02 e ao v06.
- Para explicar um comportamento de framework, ancore a resposta em v03 e nas fontes oficiais.
- Para orientar criacao de objetos, comece sempre em v07 e so depois escolha v08 ou v09.
- Para evoluir o proprio workspace com seguranca, leia `documentacao/guias/plataforma-de-contratos-do-workspace.md`.

