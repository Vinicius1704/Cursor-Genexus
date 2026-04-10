# Plataforma Universal de KB/XPZ

## Resumo

Esta rodada consolida a primeira fase forte da plataforma universal de KB/XPZ do workspace.
O projeto deixou de tratar `KB`, `XPZ`, catalogacao, planejamento, diff, validacao e docs oficiais como trilhas isoladas e passou a operar sobre uma IR GeneXus comum, com evidencias rastreaveis e saida auditavel.

Capacidades fortes desta fase:

- snapshot unificado para `KB`, `XPZ` e diretorios mistos, com `compatibility_targets`, riscos e limites operacionais
- `KB Evidence Pack` forte, com `candidate_targets`, `source_coverage`, contexto de navegacao e preparacao de trabalho para `XPZ`
- catalogo forte em `XPZ`, separando tipo declarado, familia semantica, papel de framework e capacidade de mutacao
- planner deterministico por `intent.json` ou linguagem natural, com `resolved_intent`, `ambiguity_status`, `evidence_refs`, `reference_doc_ids` e `risk_summary`
- mutacao `XPZ-first` com rollback e bundle completo de auditoria
- diff estrutural mais diff semantico por familia, com delta de papeis de framework e resumos semanticos antes/depois
- validacao pos-mudanca com consistencia do pedido, invariantes locais, pos-condicoes controladas e `proof_class` rastreavel
- corpus local forte de documentacao oficial, com manifest canonico, `chunks`, `knowledge_packs`, filtros por compatibilidade e projecoes humanas validadas

## CLIs publicos

```powershell
python utilitarios/snapshot_genexus_input.py "<entrada>" --json
python utilitarios/catalogar_objetos_genexus.py "<entrada>" --json
python utilitarios/planejar_mudanca_genexus.py "<xpz>" --intent-file intent.json --json
python utilitarios/planejar_mudanca_genexus.py "<xpz>" --request-text "Troque o source de GenericLoadRoutine para msg('novo');" --json
python utilitarios/aplicar_mudanca_xpz.py "<xpz>" --plan-file plan.json --out artefatos/exportacoes/saida.xpz --rollback-out artefatos/exportacoes/rollback.xpz --bundle-dir artefatos/exportacoes/bundle --json
python utilitarios/validar_mudanca_genexus.py "<antes>" "<depois>" --plan-file plan.json --json
python utilitarios/comparar_snapshots_genexus.py "<antes>" "<depois>" --json
python utilitarios/ingestar_docs_oficiais.py --json
python utilitarios/buscar_docs_oficiais.py --query "Business Component" --json
python utilitarios/buscar_docs_oficiais.py --query "menu" --framework-role menu_gam_bridge --compatibility gam --json
```

## O que esta forte agora

- leitura universal de entrada para `KB`, `XPZ` e diretorio misto
- leitura `KB` com `evidence_pack`, `candidate_targets`, `support_limits`, `source_coverage` e compatibilidade anunciada de forma honesta
- parse semantico forte em `XPZ` para `Procedure`, `Transaction`, `Data Provider`, `API`, `Web Panel`, `Web Master Panel`, `SDT`, `Domain` e `Menu/Pattern`
- papeis de framework de primeira classe para `GAM`, `K2BTools` e `WorkWithPlus`, sem substituir a familia GeneXus base
- mutacao forte de `Source`, `part source`, propriedades top-level e `Description` canonica em `XPZ`
- planner com `intent.json` ou linguagem natural, com bloqueio explicito de ambiguidade
- bundle padrao com `output.xpz`, `rollback.xpz`, `bundle-manifest.json`, `resolved-plan.json`, `diff.json`, `validation-report.json` e `certification-report.json`
- validacao com consistencia do pedido, invariantes locais, pos-condicoes controladas e `proof_class`
- diff com objetos alterados, objetos adicionados/removidos resumidos semanticamente e delta de framework roles
- corpus oficial com `knowledge_packs` por familia e filtros por `compatibility` e `framework_role`

## Politica operacional

- `KB` permanece superficie de leitura e suporte
- `KB` pode ajudar a inspecionar contexto, stack, navegacao, alvo e evidencias para um fluxo de mudanca
- `KB` agora tambem pode ser projetada como support pack forte para o planner, com candidatos a alvo, contexto de navegacao e justificativas rastreaveis
- o planner pode ler uma `KB` para resolver contexto e alvo, mas devolve plano nao suportado para escrita ate que exista um `XPZ` como superficie de trabalho
- `KB` nao e superficie de escrita nem de mutacao direta nesta plataforma
- `XPZ` e a superficie canonica para leitura profunda, criacao, mutacao, rollback, diff e validacao editavel

## Bundle e prova

Toda mutacao forte em `XPZ` agora produz um pacote auditavel:

- `output.xpz`
- `rollback.xpz`
- `bundle-manifest.json`
- `resolved-plan.json`
- `diff.json`
- `validation-report.json`
- `certification-report.json`

Regras operacionais adicionais:

- quando `--bundle-dir` e omitido, o bundle padrao e criado em `artefatos/exportacoes/<nome>-<hash>-bundle`
- `--out`, `--rollback-out` e `--bundle-dir` devem ficar dentro do workspace
- `--out` e `--rollback-out` nao podem colidir com o XPZ de entrada nem entre si

Sem harness adicional, a classe de prova do fluxo padrao continua fechando em `structural_verified`.
Isso significa XML valido, alvo correto, roundtrip local, verificacao de invariantes, checksums do bundle e idempotencia quando a operacao e reaplicavel.
Quando o ambiente GeneXus real estiver preparado, `aplicar_mudanca_xpz.py` e `validar_mudanca_genexus.py` agora aceitam `--real-cert-config` ou `CURSOR_GENEXUS_REAL_CERT_CONFIG` para executar import/build reais e promover a `proof_class` para `certified_real_import` ou `certified_real_build`.

Schema minimo do `real-cert.json`:

```json
{
  "policy": "critical_only",
  "import": {
    "command": ["python", "tools/import_check.py", "--before", "{before_path}", "--after", "{after_path}", "--bundle-dir", "{bundle_dir}"],
    "timeout_seconds": 300
  },
  "build": {
    "command": ["python", "tools/build_check.py", "--after", "{after_path}", "--bundle-dir", "{bundle_dir}"],
    "timeout_seconds": 300
  }
}
```

Placeholders suportados:

- `{before_path}`
- `{after_path}`
- `{bundle_dir}`
- `{changed_families_csv}`
- `{changed_framework_roles_csv}`
- `{proof_class}`

## Limites reais

- `KB` continua como superficie de leitura e suporte, nao de escrita generica
- mutacao direta em `KB` nao faz parte da estrategia atual da plataforma
- a cobertura semantica continua progressiva por familia rara de objeto, embora as familias centrais em `XPZ` ja estejam em barra forte
- a certificacao real depende de um harness local configurado no ambiente GeneXus alvo; sem ele, o fluxo continua fechando honestamente em `structural_verified`
- a certificacao real ainda depende de comandos locais confiaveis por ambiente, familia e stack; o projeto automatiza a orquestracao, mas nao inventa o runtime GeneXus
- o corpus oficial nasce de um manifest versionado, gera `knowledge_packs` e valida projecoes humanas, mas ainda nao faz ingestao remota automatica

## Testes

Os testes desta camada cobrem:

- snapshot de `KB` com evidence pack forte e cobertura estrutural honesta
- snapshot de `XPZ`
- catalogo forte de objetos
- planner por `intent.json` e por linguagem natural
- bloqueio explicito de ambiguidade
- aplicacao `XPZ-first` com rollback e bundle completo
- falha do `apply` quando a validacao ou a prova estrutural falham
- validacao pos-mudanca com consistencia do pedido, invariantes e pos-condicoes controladas
- diff estrutural e semantico entre snapshots
- ingestao do corpus local de documentacao oficial
- busca local no corpus por texto, topico, framework, `framework_role`, compatibilidade e familia

## Organizacao do codigo (atualizado 2026-04-09)

A implementacao da plataforma universal esta distribuida em:

- `utilitarios/genexus_platform.py` — fachada publica com dataclasses, snapshot/parsing, analise de objetos e pontos de entrada CLI
- `utilitarios/genexus_platform_planning.py` — resolucao de alvos e planejamento de mudancas
- `utilitarios/genexus_platform_mutation.py` — aplicacao de mutacoes XPZ com rollback e bundle
- `utilitarios/genexus_platform_validation.py` — validacao, diff, comparacao e certificacao
- `utilitarios/genexus_platform_io.py` — helpers de IO e caminhos do workspace
- `utilitarios/genexus_platform_docs.py` — integracao com o corpus de docs oficiais

Re-exports via `__getattr__` em `genexus_platform.py` garantem que importacoes existentes continuam funcionando.
