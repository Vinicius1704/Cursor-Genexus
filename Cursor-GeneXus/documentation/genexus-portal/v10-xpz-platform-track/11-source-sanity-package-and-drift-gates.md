---
id: v10-xpz-source-sanity-package-and-drift-gates
titulo: Source Sanity, Pacotes E Drift
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../genexus-knowledge/cards/concepts/xpz-source-sanity-gate.md
  - ../../genexus-knowledge/cards/concepts/xpz-package-round-collision.md
  - ../../genexus-knowledge/cards/concepts/xpz-functional-block-review.md
  - ../../genexus-knowledge/cards/concepts/xpz-metadata-drift-gate.md
confianca_maxima: confirmado
relacionados:
  - 02-conservative-build-and-sync.md
  - 03-parallel-folder-index-and-automation.md
  - 07-kb-intelligence-track.md
  - 10-agent-knowledge-preflight.md
tags:
  - portal
  - generic
  - xpz
  - source
  - gate
---

# Source Sanity, Pacotes E Drift

Esta pagina registra a atualizacao incremental assimilada do remoto `GeneXus-XPZ-Skills` no commit `46b8bcb3e3c65e86941a29aaac4f79bbd8e92d9a`. Ela complementa a trilha XPZ com quatro gates operacionais que reduzem falso positivo antes de empacotar, consultar indice ou ampliar escopo de edicao.

## Source sanity

Antes de gerar `import_file.xml` ou pacote importavel, separe duas decisoes:

- XML bem-formado
- Source GeneXus estruturalmente conservador e provavelmente importavel

Parse XML sozinho nao basta quando o objeto depende materialmente de `Source`. O agente deve revisar pares estruturais realmente tocados pela mudanca, como `Sub/EndSub`, `For each/EndFor`, `Do Case/EndCase` e `If/EndIf`. Um gate automatizado leve pode ajudar, mas nao prova importacao, especificacao, build ou runtime.

## Revisao por blocos

Antes de editar, declare o bloco primario. Um bloco adjacente so deve abrir quando existir dependencia funcional explicita. A conclusao precisa ficar no menor escopo sustentado pela evidencia.

Exemplos de blocos:

- `Procedure`: `Source`, `Rules/parm`, `Variables`, chamadas e dependencias, identidade/container, layout de relatorio.
- `DataProvider`: estrutura de saida, `Source`, contexto de navegacao, chamadas e dependencias, identidade/container.
- `Transaction`: estrutura, atributos, regras, eventos, contexto de execucao, identidade/container.
- `WebPanel`: layout, eventos, variaveis, metadata funcional serializada, identidade/container, dependencias.

## Colisao de pacote

Antes de gravar `NomeCurto_GUID_YYYYMMDD_nn.import_file.xml`, verifique se ja existe pacote com o mesmo prefixo `NomeCurto_GUID_YYYYMMDD` e o mesmo `nn`. Em caso de colisao, aborte a gravacao, retorne erro explicito e sugira o proximo `nn` livre sem autoincrementar nem escrever automaticamente.

## Drift de metadados

Quando uma pasta paralela adotar `KbIntelligence`, compare `kb-source-metadata.md`, `index-metadata` e notas locais de `AGENTS.md` ou `README.md`. Se `last_xpz_materialization_run_at` estiver ausente, se o indice estiver sem timestamp valido ou se a documentacao local declarar frescor contraditorio, trate como setup defasado. O gate bloqueado permite diagnostico minimo, nao busca ampla nem geracao.

## Limite

Estes gates nao substituem validacao real no GeneXus. Eles apenas impedem que a trilha local confunda XML valido, pacote escrito, indice existente ou documentacao local com garantia de importacao, especificacao, build ou comportamento runtime.
