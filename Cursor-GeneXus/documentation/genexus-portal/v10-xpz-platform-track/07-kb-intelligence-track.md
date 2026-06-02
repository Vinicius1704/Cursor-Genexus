---
id: v10-xpz-kb-intelligence-track
titulo: Trilha KB Intelligence XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - 04-remote-markdown-coverage.md
  - ../../guides/kb-intelligence-local-playbook.md
confianca_maxima: sinal forte
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-sync/SKILL.md
  - ../../guides/estado-operacional-atual-do-projeto.md
  - ../../guides/kb-intelligence-local-playbook.md
tags:
  - portal
  - generic
  - xpz
  - kbintelligence
  - index
---

# Trilha KB Intelligence XPZ

Este capitulo consolida os Markdown remotos sobre KB Intelligence, contratos de fase, investigacao funcional, `functional-trace-basic`, update incremental, scripts e historico operacional. O detalhamento executavel fica no [KB Intelligence Local Playbook](../../guides/kb-intelligence-local-playbook.md), e o mapa de estado atual fica no [Estado Operacional Atual do Projeto](../../guides/estado-operacional-atual-do-projeto.md).

## Modelo local

KB Intelligence entra como indice derivado, nunca como atalho para ler diretamente SQLite ou XML fora de gate. O fluxo local exige que `genexus-xpz-kb-parallel-setup` libere a estrutura antes de `genexus-xpz-index-triage`.

O workspace possui motor executavel em `utilities/genexus_kb_intelligence.py`. Ele aceita tres entradas de leitura:

- pasta XML paralela, normalmente `ObjetosDaKbEmXml`
- `.xpz` exportado
- `.xml` exportado

O motor grava SQLite regeneravel com tabelas `metadata`, `objects`, `evidence` e `relations`, e mantem `schema_version = 2` para bloquear consulta contra indice legado. O SQLite e derivado: pode ser descartado e reconstruido quando o XPZ/XML de origem mudar.

A rodada `b00e213` adiciona catalogo efetivo de tipos, `queryableByKbIntelligence`, assinatura do extrator, status de inventario, `attribute-info` e `transaction-writable-attributes`. Queries semanticas em tipo nao consultavel retornam bloqueio de catalogo com exit `11`.

## CLI local

Build basico:

```bash
python utilities/genexus_kb_intelligence.py build --input caminho --input-kind auto --output-path artifacts/temporary/kb-intelligence.sqlite
```

Consulta basica:

```bash
python utilities/genexus_kb_intelligence.py query --index-path artifacts/temporary/kb-intelligence.sqlite --query index-metadata --format text
```

Validacao de casos sinteticos:

```bash
python utilities/genexus_kb_intelligence.py validate-queries --index-path artifacts/temporary/kb-intelligence.sqlite --validation-cases-path cases.json
```

Use `--source-metadata-path` somente quando o arquivo de metadata for explicito e sanitizado. Use `--fail-on-validation-failure` quando a validacao fizer parte de gate automatizado.

## Contratos de consulta

Consultas funcionais devem registrar pergunta, escopo, fonte derivada, filtros aplicados e nivel de confianca. Resultado ausente no indice e sinal de investigacao, nao prova absoluta de inexistencia.

Consultas suportadas pelo contrato local:

- `index-metadata`
- `search-objects`
- `list-by-type`
- `object-info`
- `who-uses`
- `what-uses`
- `show-evidence`
- `impact-basic`
- `functional-trace-basic`

`impact-basic` resume impacto tecnico direto. `functional-trace-basic` ajuda a montar uma trilha inicial, mas a resposta final ainda depende da leitura do XML oficial e deve separar evidencia direta, leitura adicional, inferencia forte e hipotese.

## Papel de cada consulta

- `index-metadata`: mostra schema, input, timestamps e parametros de build.
- `search-objects`: localiza candidatos por tipo e nome.
- `list-by-type`: lista inventario por tipo para triagem controlada, sem provar uso funcional.
- `object-info`: resume um objeto e suas relacoes diretas.
- `who-uses`: mostra origens que dependem do alvo informado.
- `what-uses`: mostra destinos referenciados pela origem informada.
- `show-evidence`: abre a evidencia indexada de uma relacao ou par origem/destino.
- `impact-basic`: combina dependentes e dependencias para triagem tecnica.
- `functional-trace-basic`: organiza uma resposta inicial com evidencias, proximas leituras e limites.

## Escopo de extracao

O extrator local cobre inventario de objetos, chamadas diretas, chamadas por `.Call()`, links por `.Link()`, referencias a `DataProvider`, leituras `For each` contra `Table`, pistas de Business Component por `.Load()`, vinculos `Transaction -> Table/Attribute`, `Attribute -> Domain`, relacoes `SDT` por custom type e referencias `WorkWithForWeb -> Transaction/WebPanel/Procedure` quando os destinos existem no inventario local.

Esse escopo e deliberadamente tecnico e conservador. Ele orienta busca, impacto direto e leitura funcional inicial, mas nao fecha regra de negocio, navegacao, runtime, permissoes, reorg, WorkWithPlus ou consistencia da KB. Para esses pontos, a conclusao depende do XML oficial, dos cards de gate e da validacao GeneXus real.

## Frescor

O indice so deve apoiar triagem ampla quando houver metadata explicita. O motor grava `last_index_build_run_at` e aceita `last_xpz_materialization_run_at` apenas quando ele vier de `--source-metadata-path`; nao inferir frescor por data de arquivo.

Estados de decisao:

- liberado: gate da pasta paralela valido, `schema_version = 2` compativel, catalogo efetivo entendido e indice construido depois da materializacao declarada.
- diagnostico minimo: metadata ausente, contraditoria ou incompleta; permite explicar o bloqueio e sugerir rebuild/sync.
- bloqueado: schema ausente, schema incompativel, pasta real da KB, gate falho ou indice mais antigo que a materializacao.

Ausencia no indice nao prova inexistencia. Ela significa apenas que o extrator local nao encontrou evidencia dentro do escopo indexado.

## Update incremental

O estudo remoto de update incremental vira diretriz local: preferir atualizacao pequena quando o gate, a origem e o delta sao confiaveis; preferir rebuild completo quando ha duvida sobre frescor do indice.

## Historico

Os documentos historicos do remoto registram evolucao de fases. No workspace local, eles sao tratados como memoria de projeto externo e entram apenas como aprendizado metodologico: fases, estabilizacao, checkpoints, validacao e encerramento.

## Uso local

- preparar pasta paralela e gate antes de consultar
- reconstruir indice com `genexus_kb_intelligence.py build` quando sync mudar a entrada
- consultar `index-metadata` antes de qualquer pergunta ampla
- validar consultas sinteticas com `genexus_kb_intelligence.py validate-queries`
- manter respostas funcionais separando evidencia, inferencia e pendencia

## Handoff

- se o gate da pasta paralela falhar, voltar para `genexus-xpz-kb-parallel-setup`
- se o XPZ/XML precisar ser sincronizado, voltar para `genexus-xpz-sync`
- se a pergunta exigir leitura de XML bruto, usar `genexus-xpz-reader`
- se a triagem virar alteracao de objeto ou pacote, aplicar SourceSanity, colisao de pacote, gate de `Procedure` de relatorio quando aplicavel e revisao por blocos antes de empacotar
