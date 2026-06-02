# KB Intelligence Local Playbook

Este guia define o uso local e seguro do motor `utilities/genexus_kb_intelligence.py`. Ele e normativo para agentes e humanos que precisem gerar, consultar ou validar um indice derivado de objetos GeneXus a partir de pasta XML paralela, `.xpz` ou `.xml` exportado.

Para o mapa completo do estado atual do workspace, incluindo comandos publicos, gates MSBuild/GeneXus, manifesto de scripts XPZ e linha de base de validacao, consulte [estado-operacional-atual-do-projeto.md](./estado-operacional-atual-do-projeto.md).

## Objetivo

O KB Intelligence local cria um SQLite regeneravel para triagem tecnica inicial. Ele ajuda a localizar objetos, relacoes diretas, evidencias de chamada e planos de leitura funcional, sem transformar o indice em fonte normativa.

Use este guia quando a tarefa envolver:

- `KbIntelligence`
- indice derivado
- triagem de impacto
- pergunta funcional curta apoiada por objetos GeneXus
- sync de XPZ para pasta paralela
- validacao de frescor entre XML materializado e SQLite
- investigacao antes de alteracao de objeto coberto por indice

## Posicao na arquitetura

O motor local fica entre a materializacao XPZ/XML e a leitura humana:

1. A fonte normativa e o XPZ/XML exportado pelo GeneXus.
2. A pasta paralela guarda copia operacional derivada, fora da KB real.
3. O SQLite `kb-intelligence.sqlite` e reconstruivel a partir dessa entrada.
4. As consultas respondem somente o que o extrator consegue observar.
5. A conclusao funcional continua exigindo leitura do XML oficial quando a pergunta depender de semantica.

O indice reduz custo de busca e prepara evidencias. Ele nao prova importacao, especificacao, build, navegacao, permissoes, runtime, nem ausencia absoluta de objeto ou uso.

Metodologia funcional atual: o indice orienta a ordem de leitura; o XML oficial fecha a semantica. Uma resposta funcional deve deixar claro quando esta usando somente relacao tecnica indexada e quando abriu o XML oficial para confirmar regra, evento, layout ou contexto de negocio.

## Entradas aceitas

`genexus_kb_intelligence.py build` aceita tres formatos:

| Entrada | Uso | Observacao |
|---|---|---|
| `source-root` | Pasta materializada por tipo, normalmente `ObjetosDaKbEmXml` | Melhor formato para pasta paralela ja sincronizada |
| `xpz` | Arquivo `.xpz` exportado | Leitura direta sem materializar XML intermediario |
| `xml` | XML exportado ou XML de objeto | Util para pacote descompactado ou fixture sintetica |

Use `--input-kind auto` quando o caminho for claro. Use `--input-kind source-root|xpz|xml` quando quiser eliminar ambiguidade.

## Saidas geradas

O build cria um SQLite com quatro tabelas principais:

| Tabela | Papel |
|---|---|
| `metadata` | Schema, input, escopo e timestamps explicitos |
| `objects` | Inventario de objetos detectados |
| `evidence` | Trechos, linhas, snippets e regra extratora |
| `relations` | Relacoes diretas entre origem e destino |

O schema atual e `schema_version = 2`. Se uma consulta encontrar schema ausente, schema 1 ou qualquer versao incompativel, a resposta correta e rebuild. Nao contorne lendo tabelas manualmente.

O schema 2 tambem grava `extractor_signature`, `inventory_validation_status`, `object_type_catalog_version`, `object_type_catalog_type_count` e `object_type_catalog_override_path`. Esses campos registram a assinatura do extrator e o catalogo efetivo usado pela rodada.

## Catalogo efetivo de tipos

O catalogo base fica em `documentation/references/gx-object-type-catalog.json`. O motor aceita override local quando a pasta paralela declarar um catalogo proprio:

- `--parallel-kb-root PATH`: procura `scripts/gx-object-type-catalog.override.json` dentro da pasta paralela;
- `--catalog-override-path PATH`: usa explicitamente o arquivo informado.

O override vence a entrada base apenas para o tipo declarado. Ele nao transforma a KB externa em memoria fixa; serve para registrar descoberta local auditavel antes de rebuild/consulta.

Quando um tipo tem `queryableByKbIntelligence=false`, as queries semanticas `who-uses`, `what-uses`, `impact-basic` e `functional-trace-basic` retornam `blocked=true`, `reason=QUERY_NOT_SEMANTIC_FOR_TYPE` e exit `11`. Use `object-info`, `search-objects`, `list-by-type` ou leitura XML controlada para diagnostico minimo.

## Metadata e frescor

O motor sempre grava `last_index_build_run_at`. Esse campo diz quando o SQLite foi gerado.

O motor so grava `last_xpz_materialization_run_at` quando o valor vier explicitamente de `--source-metadata-path`. Ele nao infere frescor por data de arquivo, data de diretorio, `lastUpdate` dos objetos, `generated_at`, relatorio de validacao ou qualquer metadata aproximada.

Antes de triagem ampla em acervo real, compare:

- `last_xpz_materialization_run_at` em `kb-source-metadata.md`
- `last_index_build_run_at` em `query index-metadata`
- status do gate de pasta paralela
- notas locais de setup quando existirem

Regra operacional:

- se `last_index_build_run_at >= last_xpz_materialization_run_at`, o indice pode apoiar triagem inicial;
- se qualquer timestamp explicito estiver ausente, invalido ou defasado, bloqueie triagem ampla;
- com gate bloqueado, faca apenas diagnostico minimo de estrutura/metadados;
- nao abra XML oficial de objeto como fallback para responder pergunta de negocio quando o bloqueio for de frescor.

## Comandos

Gerar indice de pasta paralela:

```bash
python utilities/genexus_kb_intelligence.py build \
  --input "C:\KB\Paralela\ObjetosDaKbEmXml" \
  --input-kind source-root \
  --output-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --source-metadata-path "C:\KB\Paralela\kb-source-metadata.md" \
  --parallel-kb-root "C:\KB\Paralela"
```

Gerar indice de XPZ avulso:

```bash
python utilities/genexus_kb_intelligence.py build \
  --input "C:\Exports\pacote.xpz" \
  --input-kind xpz \
  --output-path "C:\Exports\kb-intelligence.sqlite"
```

Consultar metadata:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query index-metadata \
  --format text
```

Buscar objetos:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query search-objects \
  --object-name "*Pedido*" \
  --limit 20 \
  --format text
```

Consultar objeto:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query object-info \
  --object-type Procedure \
  --object-name procPedido \
  --format text
```

Consultar atributo:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query attribute-info \
  --object-name CustomerId \
  --format text
```

Consultar atributos gravaveis de Transaction:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query transaction-writable-attributes \
  --object-type Transaction \
  --object-name trnCustomer \
  --format text
```

Consultar dependentes:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query who-uses \
  --object-type Procedure \
  --object-name procPedido \
  --limit 20 \
  --format text
```

Consultar dependencias:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query what-uses \
  --object-type WebPanel \
  --object-name wpPedido \
  --limit 20 \
  --format text
```

Auditar evidencia:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query show-evidence \
  --source-type WebPanel \
  --source-name wpPedido \
  --target-type Procedure \
  --target-name procPedido \
  --format text
```

Triagem de impacto:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query impact-basic \
  --object-type Procedure \
  --object-name procPedido \
  --limit 20 \
  --format text
```

Triagem funcional inicial:

```bash
python utilities/genexus_kb_intelligence.py query \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --query functional-trace-basic \
  --object-type Procedure \
  --object-name procPedido \
  --limit 20 \
  --format text
```

Validar consultas sinteticas:

```bash
python utilities/genexus_kb_intelligence.py validate-queries \
  --index-path "C:\KB\Paralela\KbIntelligence\kb-intelligence.sqlite" \
  --validation-cases-path ".\cases.json" \
  --validation-report-path ".\validation-report.json" \
  --fail-on-validation-failure
```

## Consultas suportadas

| Query | Requer | Retorna | Limite |
|---|---|---|---|
| `index-metadata` | `--index-path` | metadata operacional e `last_index_build_run_at` | Nao valida sozinho o frescor da pasta paralela |
| `search-objects` | `--object-name`, opcional `--object-type` | objetos por nome/padrao | Busca por nome nao prova relevancia funcional |
| `list-by-type` | `--object-type` | objetos daquele tipo, ordenados por nome | Inventario por tipo nao prova uso funcional |
| `object-info` | tipo e nome | objeto, arquivo, contagem de entradas/saidas | Contagens dependem do escopo extraido |
| `who-uses` | tipo e nome | origens que apontam para o alvo | Mostra relacao tecnica direta |
| `what-uses` | tipo e nome | destinos usados pela origem | Mostra relacao tecnica direta |
| `show-evidence` | `--relation-id` ou origem/destino | snippet, linha, regra e papel da evidencia | Snippet nao substitui leitura do XML |
| `impact-basic` | tipo e nome | dependentes e dependencias diretas | Nao representa impacto runtime completo |
| `functional-trace-basic` | tipo e nome | trilha tecnica, plano de leitura e contrato de resposta | Nao interpreta regra de negocio automaticamente |

## Contrato de resposta funcional

Quando usar `functional-trace-basic`, a resposta final do agente deve separar:

- `Evidencia direta`: relacoes e snippets retornados pelo indice
- `Leitura adicional do XML`: arquivos que precisam ser abertos para conclusao
- `Inferencia forte`: conclusoes sustentadas por evidencia direta e leitura
- `Hipotese`: possibilidades que ainda precisam de validacao

Nao misture hipotese com evidencia. Nao trate relacao tecnica direta como prova funcional completa.

Se o XML oficial ainda nao foi lido, declare isso como limite. Se o indice nao encontrou um objeto ou relacao, diga apenas que a evidencia nao esta no indice consultado; ausencia no indice nao prova inexistencia.

## Escopo atual de extracao

O motor local indexa inventario de objetos e relacoes diretas observadas em `Source` efetivo e em XML estrutural suportado. O escopo implementado cobre chamadas diretas e chamadas por `.Call()` para `Procedure`, links por `.Link()` para `WebPanel`, chamadas diretas para `DataProvider`, leituras `For each` contra `Table`, pistas de Business Component por `.Load()`, vinculos `Transaction -> Table/Attribute`, `Attribute -> Domain`, `SDT -> Transaction/SDT/Domain/Table/Attribute` por `ATTCUSTOMTYPE`/custom type, e referencias `WorkWithForWeb -> Transaction/WebPanel/Procedure` quando os destinos existem no inventario local.

Esse escopo e deliberadamente conservador. Relacoes semanticas mais profundas, regras de runtime, inferencia de WorkWithPlus, impacto de reorg e navegacao funcional ainda exigem leitura do XML oficial e validacao GeneXus real. Novas expansoes devem entrar por testes sinteticos e contrato documentado antes de uso operacional.

Mesmo com essas expansoes, use cards da Knowledge Layer para orientar leitura manual: WorkWithWeb CDATA, UCW `gxControlType`, transaction coherence e runtime freshness sao gates de leitura e handoff, nao provas finais do SQLite por si so.

## Validacao com casos sinteticos

Casos de validacao devem ser genericos e sem dados reais de KB externa.

Formato para consultas:

```json
{
  "cases": [
    {
      "query": "impact-basic",
      "object": "Procedure:procExemplo",
      "should_exist": true,
      "expected_dependents": ["WebPanel:wpExemplo"],
      "expected_dependencies": ["DataProvider:dpExemplo"]
    }
  ]
}
```

Formato para relacao de build:

```json
{
  "cases": [
    {
      "source": "Procedure:procOrigem",
      "target": "Procedure:procDestino",
      "expected_rule": "procedure_dot_call",
      "should_exist": true
    }
  ]
}
```

Use `--fail-on-validation-failure` quando o resultado fizer parte de gate automatizado.

## Fluxo operacional recomendado

1. Rode preflight:

   ```bash
   python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
   ```

2. Confirme a pasta paralela e o gate estrutural.
3. Sincronize XPZ/XML para a area operacional quando aplicavel.
4. Atualize `kb-source-metadata.md` com `last_xpz_materialization_run_at` explicito.
5. Gere o SQLite com `build`.
6. Consulte `index-metadata`.
7. Compare frescor antes de responder pergunta ampla.
8. Use `search-objects`, `impact-basic` ou `functional-trace-basic` conforme a pergunta.
9. Abra XML oficial indicado quando a resposta exigir semantica.
10. Registre limites, pendencias e validacoes na resposta ou handoff.

## Bloqueios obrigatorios

Bloqueie triagem ampla quando:

- a pasta paralela nao passou no gate;
- a pasta parece ser a KB real;
- `kb-source-metadata.md` nao existe quando frescor for requisito;
- `last_xpz_materialization_run_at` esta ausente;
- `index-metadata` falha;
- `schema_version` esta ausente ou diferente do esperado;
- `last_index_build_run_at` esta ausente;
- o indice e mais antigo que a ultima materializacao;
- ha divergencia entre docs locais e metadata operacional;
- o usuario pede conclusao funcional que dependeria de XML ainda nao lido.

Em bloqueio, explique o motivo e ofereca regeneracao, sync ou validacao. Nao tente "salvar" a resposta com leitura manual ampla.

## Relacao com PowerShell e MSBuild

Os templates PowerShell em `templates/powershell/xpz-platform/` sao exemplos revisaveis. Eles nao sao comandos oficiais.

- `Test-KbGate.example.ps1` mostra a ideia de gate estrutural.
- `Update-KbFromXpz.example.ps1` mostra o fluxo XPZ para pasta paralela e rebuild do indice.
- `Invoke-GeneXusXpzExport.example.ps1` e `Invoke-GeneXusXpzImport.example.ps1` mostram preview seguro de MSBuild.
- `Test-GeneXusMsBuildSetup.example.ps1` mostra sondagem de caminhos.
- `Invoke-GeneXusKbBuildAll.example.ps1`, `Invoke-GeneXusKbSpecifyGenerate.example.ps1` e `Watch-GeneXusMsBuildLog.example.ps1` mostram handoff externo para build pos-import.
- `Test-GeneXusRuntimeFreshness.example.ps1`, `Test-GeneXusKbConsistency.example.ps1` e `Test-GeneXusTransactionCoherence.example.ps1` mostram diagnosticos seguros antes de conclusoes funcionais.

Qualquer promocao desses templates para script operacional exige revisao propria, aprovacao explicita, logs JSON, backup externo para import real e validacao em GeneXus.

## Relacao com outros utilitarios

- `genexus_knowledge.py`: preflight e cards antes de agir.
- `inspect_xpz.py`: leitura estrutural de XPZ e XML.
- `compose_xpz.py`: composicao conservadora de XPZ.
- `validate_genexus_source.py`: sanity de Source antes de empacotar.
- `genexus_platform.py`: pipeline de snapshot, catalogo, plano, apply e validate.
- `workspace_contracts.py`: validacao da superficie documentada.

## Higiene de persistencia

Nao versionar:

- SQLite de KB real;
- XML materializado de KB externa;
- relatorio com nomes/caminhos privados;
- casos de validacao derivados de uma KB de terceiro;
- `kb-source-metadata.md` real contendo path, usuario ou GUID privado.

Versionar apenas:

- codigo do motor;
- fixtures sinteticas;
- documentacao generica;
- templates sanitizados;
- casos de teste sem memoria de terceiros.

## Troubleshooting

`IndexPath not found`:

- confirme o caminho do SQLite;
- rode `build`;
- verifique se o output foi escrito em area permitida.

`Index schema version mismatch`:

- descarte o SQLite antigo;
- rode rebuild completo com o motor atual;
- nao leia SQLite direto para contornar.

`Unknown GeneXus object type GUID`:

- o XML contem tipo nao mapeado;
- atualize o mapa de tipos com teste sintetico;
- nao chute a familia pelo nome do arquivo.

`Ambiguous names differing only by case`:

- ha objetos do mesmo tipo que diferem apenas por maiuscula/minuscula;
- resolva a ambiguidade antes de consulta case-insensitive;
- nao escolha arbitrariamente.

`functional-trace-basic` retornou pouco:

- confira frescor do indice;
- use `object-info`, `who-uses`, `what-uses` e `show-evidence`;
- abra XML indicado se a pergunta exigir semantica;
- registre que ausencia no indice nao prova inexistencia.

## Checklist de aceite

Antes de declarar uma rodada de KB Intelligence pronta:

- preflight executado ou dispensado por ser tarefa puramente documental;
- entrada identificada como `source-root`, `xpz` ou `xml`;
- pasta paralela validada quando aplicavel;
- metadata explicita revisada quando frescor importa;
- SQLite gerado com `schema_version` esperado;
- `index-metadata` consultado;
- casos sinteticos relevantes passaram;
- resposta/handoff separa evidencia, inferencia e limites;
- nenhuma memoria de KB externa foi versionada.
