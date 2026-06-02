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
  - ../../genexus-knowledge/cards/concepts/xpz-runtime-freshness-gate.md
  - ../../genexus-knowledge/cards/concepts/xpz-transaction-coherence.md
confianca_maxima: confirmado
relacionados:
  - 02-conservative-build-and-sync.md
  - 03-parallel-folder-index-and-automation.md
  - 07-kb-intelligence-track.md
  - 10-agent-knowledge-preflight.md
  - ../../guides/kb-intelligence-local-playbook.md
tags:
  - portal
  - generic
  - xpz
  - source
  - gate
---

# Source Sanity, Pacotes E Drift

Esta pagina registra a atualizacao incremental assimilada do remoto `GeneXus-XPZ-Skills` ate o commit `b00e213f09710cdd2ad5799adc95b3b4a0fb82b6`. Ela complementa a trilha XPZ com gates operacionais que reduzem falso positivo antes de empacotar, consultar indice, auditar setup, planejar build pos-import ou ampliar escopo de edicao.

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

## Escopo delta-only

Antes de escrever XPZ ou `import_file.xml`, confira que o inventario do pacote contem somente objetos novos ou materialmente alterados e dependencias minimas. Bloqueie o pacote se ele trouxer `KnowledgeBase`, filhos `Version`/`Environment` de `Source`, catalogo global `Attributes`, objetos inalterados ou Dependencies copiadas apenas porque existiam no XPZ de referencia.

Use metadata global somente para leitura, comparacao e diagnostico. Em pacote de importacao, ela aumenta risco de conflito e pode fazer o GeneXus tentar reprocessar superficies que nao pertencem a mudanca.

## Colisao de pacote

Antes de gravar `NomeCurto_GUID_YYYYMMDD_nn.import_file.xml`, verifique se ja existe pacote com o mesmo prefixo `NomeCurto_GUID_YYYYMMDD` e o mesmo `nn`. Em caso de colisao, aborte a gravacao, retorne erro explicito e sugira o proximo `nn` livre sem autoincrementar nem escrever automaticamente.

Quando a pasta paralela tiver wrapper local, a verificacao deve ser deterministica: `Test-*KbPackageCollision.ps1` delega ao motor compartilhado `Test-XpzPackageCollision.ps1`. O resultado esperado e `COLLISION_OK` ou `BLOCK: _nn ja existe... proximo livre: _mm`. Um `BLOCK` encerra a tentativa antes de qualquer escrita.

## Procedure de relatorio

Para `Procedure` de relatorio, a camada `Rules` deve conter assinatura e regras, enquanto `Source` deve conter fluxo procedural como `Output_file(...)`, `Header`, `Footer`, `For each` e `print printBlock...`. Antes do empacotamento:

- carregar `05b-procedure-relatorio-familias-e-templates.md` quando usar molde pronto;
- tratar entidades XML escapadas dentro de `CDATA` literal de Source, como `&amp;`, `&quot;`, `&gt;` e `&lt;`, como erro de materializacao;
- validar coerencia entre cada `print printBlock...` no `Source` e o layout, incluindo `PrintBlock` materializado e `RPT_INTERNAL_NAME` coerente.

Ausencia de correspondencia `Source <-> layout` bloqueia o pacote mesmo quando o XML estiver bem-formado.

## WorkWithWeb CDATA e UCW

WorkWithForWeb guarda configuracoes em CDATA com hierarquia propria. O agente deve ancorar edicoes por `selection`, `tab code` ou grid especifico, nunca por regex generica de `<actions>`. O card `xpz-workwithweb-cdata-anchor` existe para lembrar que um XML bem-formado ainda pode estar semanticamente errado se a acao for inserida no nivel incorreto.

Para UCW, o card `xpz-ucw-gxcontroltype-reference` orienta leitura de `gxControlType`. FileUpload exige conferencia de SDT, propriedades como `AttCollection=True` e eventos suportados pelo XML alvo. Nao extrapole de outro controle nem transforme catalogo curado em verdade da KB sem abrir o XML oficial.

## Transaction coherence

Quando `Transaction` for alterada, valide `Structure`, `Rules`, `Events` e sinais de Business Component como conjunto. `Test-*TransactionCoherence.ps1` e template diagnostico; ele nao prova importacao nem build, mas evita pacote com blocos contraditorios. Se a coerencia minima falhar, o pacote fica bloqueado ate revisao manual.

## Import envelope

`Build-*ImportFileEnvelope.ps1` e `Test-*ImportFileEnvelope.ps1` modelam envelope `import_file.xml` em preview. Use-os somente depois de SourceSanity, colisao de pacote e revisao de familia de objeto. Envelope valido e candidato revisavel, nao evidencia de importacao real.

## Drift de metadados

Quando uma pasta paralela adotar `KbIntelligence`, compare `kb-source-metadata.md`, `index-metadata` e notas locais de `AGENTS.md` ou `README.md`. Se `last_xpz_materialization_run_at` estiver ausente, se o indice estiver sem timestamp valido ou se a documentacao local declarar frescor contraditorio, trate como setup defasado. O gate bloqueado permite diagnostico minimo, nao busca ampla nem geracao.

Campos normativos:

- `last_index_build_run_at`: gerado pelo build do SQLite; indica quando o indice foi criado.
- `last_xpz_materialization_run_at`: aceito somente se vier explicitamente de metadata fornecida; indica quando a pasta XML paralela foi materializada a partir do XPZ/XML oficial.
- `input_kind`: indica se o indice veio de `source-root`, `xpz` ou `xml`.
- `source_root` ou `source_xpz`: registra a origem operacional da rodada, com cuidado para nao versionar path privado.

Comparacao minima:

- se `last_index_build_run_at` falta, o indice nao pode sustentar triagem.
- se `last_xpz_materialization_run_at` falta quando a entrada real depende de pasta paralela, o setup esta incompleto.
- se `last_index_build_run_at` e anterior a `last_xpz_materialization_run_at`, reconstrua o indice.
- se docs locais afirmam frescor que a metadata nao sustenta, trate como drift documental.
- se `schema_version` estiver ausente, for `1` ou incompativel, o unico caminho correto e rebuild com o motor atual.
- se `queryableByKbIntelligence=false` bloquear consulta semantica, respeite o bloqueio e use diagnostico minimo ou leitura controlada.

O guia detalhado deste gate fica em [kb-intelligence-local-playbook](../../guides/kb-intelligence-local-playbook.md).

## Metadata wrapper e setup audit

Pastas paralelas que adotam `KbIntelligence` podem publicar wrappers locais para leitura e validacao de metadata:

- `Get-*KbMetadata.ps1`: expoe `last_xpz_materialization_run_at`, `kb_name` e `source_guid`.
- `Test-*KbMetadataWrapper.ps1`: delega a `Test-XpzKbMetadataWrapper.ps1` e valida o contrato funcional do wrapper.
- `Test-*KbSetupAudit.ps1`: delega a `Test-XpzSetupAudit.ps1` e consolida `sync/materializacao`, `indice/gate`, `metadata wrapper`, `empacotamento local` e `estado_operacional_sugerido`.

O audit agregado nao substitui os gates especificos. Ele serve para handoff curto e diagnostico de setup. Se o wrapper local retornar `(ausente)` para campos que existem em formato documentado no `kb-source-metadata.md`, a correcao preferida e atualizar o wrapper local e rerodar o gate, sem alterar a metadata real.

`Test-*WrapperInventory.ps1` e diagnostico de cobertura de wrappers. Ele lista ausente, orfao ou quebrado, mas nao copia, remove nem corrige automaticamente.

## Runtime freshness e KB consistency

Build pos-import pertence ao handoff externo controlado. `Test-*RuntimeFreshness.ps1` compara evidencias explicitas de artefatos gerados e logs; nao infere frescor por data isolada de arquivo. `Test-*KbConsistency.ps1` planeja CheckKnowledgeBase em modo diagnostico; `Fix` e qualquer reorg exigem aprovacao humana e backup externo.

## Limite

Estes gates nao substituem validacao real no GeneXus. Eles apenas impedem que a trilha local confunda XML valido, pacote escrito, wrapper presente, indice existente ou documentacao local com garantia de importacao, especificacao, build ou comportamento runtime.
