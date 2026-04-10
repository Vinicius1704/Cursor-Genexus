# Cursor-GeneXus

Workspace read-only para estudo, documentacao e analise de KBs e XPZs GeneXus, com portal tecnico em PT-BR, utilitarios de inspecao, skills operacionais e base de referencia sobre GeneXus, GAM, K2BTools e WorkWithPlus. Usa `ExternalProject` e `ExternalProject` como pseudonimos operacionais dos clientes analisados, com foco em estudo seguro, segregacao de stack, reutilizacao, privacidade e contratos estruturais para humanos e agentes.

## Visao geral

Este repositorio organiza uma plataforma de aprendizado e operacao para GeneXus centrada em quatro camadas:

- documentacao enciclopedica em PT-BR
- utilitarios Python para leitura e triagem read-only
- skills operacionais para orientar analise futura
- contratos, validadores e catalogos para manter o workspace coerente

Nesta rodada, o workspace consolidou a primeira fase forte da plataforma universal de KB/XPZ:

- snapshot unificado para `KB`, `XPZ` e diretorios mistos, com IR comum, compatibilidade-alvo e riscos operacionais
- evidence pack forte de `KB`, com `candidate_targets`, `support_limits`, compatibilidade e preparacao de trabalho para `XPZ`
- catalogo universal de objetos com catalogo forte em `XPZ`, com classificacao, evidencia semantica, papeis de framework e capacidade de mutacao separados
- planner deterministico de mudanca por `intent.json` ou linguagem natural, com `resolved_intent`, `ambiguity_status`, `evidence_refs`, `reference_doc_ids` e `risk_summary`
- aplicacao `XPZ-first` com rollback, bundle completo de auditoria e trilha de prova estrutural ou certificacao real configuravel
- diff estrutural mais diff semantico por familia, com delta de papeis de framework e resumo semantico
- validacao pos-mudanca com consistencia do pedido, invariantes locais, pos-condicoes controladas e `proof_class` em `structural_verified`, `certified_real_import` ou `certified_real_build`
- corpus local forte de documentacao oficial, com manifest canonico, indices semanticos, `chunks`, `knowledge_packs`, `compatibility slices` e busca offline para agentes

O diretorio `C:\KBs\ExternalProject` e tratado como fonte somente leitura. Toda escrita acontece apenas dentro deste workspace.
Como regra de produto, `KB` permanece superficie de leitura e suporte. Ele orienta descoberta de contexto, stack, navegacao e evidencia, mas nao e superficie de escrita. O artefato canonico para leitura profunda, criacao, mutacao, diff e validacao editavel continua sendo `XPZ`.

O catalogo universal passou a tratar quatro dimensoes distintas:

- `tipo declarado`: o tipo resolvido a partir de `Dependencies`, namespaces ou fallback controlado
- `familia semantica`: a classificacao GeneXus base do objeto em `XPZ`
- `papel de framework`: a camada adicional de `GAM`, `K2BTools` ou `WorkWithPlus` quando a evidencia confirma essa leitura
- `capacidade de mutacao`: o que pode ser alterado com seguranca no `XPZ`, sem confundir editabilidade com entendimento

`ExternalProject` e `ExternalProject` sao a fronteira publica de privacidade do workspace. Documentacao, codigo versionado, fixtures, stdout e JSON gerado pelos utilitarios devem expor apenas esses aliases. Quando um caminho local real for necessario para execucao, ele deve entrar apenas por variavel de ambiente como `CURSOR_GENEXUS_AURORA_ERP_KB_DIR` ou `CURSOR_GENEXUS_BOREAL_KB_DIR`, nunca como identidade publicada.

## Estrutura principal

- [documentacao/README.md](documentacao/README.md)
  - hub da documentacao versionada, indices e contratos
- [documentacao/portal-genexus/README.md](documentacao/portal-genexus/README.md)
  - porta de entrada do portal enciclopedico
- [documentacao/analises/](documentacao/analises)
  - dossies, relatorios e inventarios consolidados
- [documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md](documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md)
  - auditoria tecnica mais recente do codigo, testes e documentacao
- [documentacao/analises/2026-04-08-plataforma-universal-kb-xpz.md](documentacao/analises/2026-04-08-plataforma-universal-kb-xpz.md)
  - resumo da nova camada universal de snapshot, planejamento, mutacao e validacao
- [documentacao/guias/](documentacao/guias)
  - playbooks e metodo de trabalho
- [documentacao/guias/plataforma-de-contratos-do-workspace.md](documentacao/guias/plataforma-de-contratos-do-workspace.md)
  - contrato editorial e tecnico para portal, skills e catalogos
- [documentacao/referencias/](documentacao/referencias)
  - mapa de fontes oficiais e comunitarias
  - fonte canonica do corpus oficial local, incluindo `knowledge_packs`, `compatibility slices` e busca offline
  - manifest canonico em `documentacao/referencias/corpus-docs-oficiais-manifest.json`
- [habilidades-em-preparacao/](habilidades-em-preparacao)
  - skills para GeneXus, KB read-only, menu/permissoes e XPZ
- [utilitarios/](utilitarios)
  - CLIs e bibliotecas locais para inspecao e automacao
- [testes/](testes)
  - testes automatizados dos utilitarios read-only e `XPZ-first`

## Comece aqui

1. Leia o portal central:
   - [documentacao/portal-genexus/README.md](documentacao/portal-genexus/README.md)
2. Para contexto rapido do caso real:
   - [documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md](documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md)
   - [documentacao/analises/2026-04-06-external-project-xpz-dossie.md](documentacao/analises/2026-04-06-external-project-xpz-dossie.md)
3. Para fluxo de leitura seguro:
   - [documentacao/guias/genexus-kb-readonly-playbook.md](documentacao/guias/genexus-kb-readonly-playbook.md)
4. Para o contrato atual do workspace:
   - [documentacao/guias/plataforma-de-contratos-do-workspace.md](documentacao/guias/plataforma-de-contratos-do-workspace.md)
   - [documentacao/analises/2026-04-08-catalogo-workspace-contratual.md](documentacao/analises/2026-04-08-catalogo-workspace-contratual.md)

## Utilitarios principais

Todos os scripts atuais usam apenas a biblioteca padrao do Python, sem dependencias externas (PyPI). Os modulos locais em `utilitarios/` se importam mutuamente via `try/except ImportError`.

```powershell
python utilitarios/inspect_genexus_kb.py "C:\KBs\ExternalProject"
python utilitarios/search_nav_objects.py "C:\KBs\ExternalProject" --query "WWPedido" --kind wwp --json
python utilitarios/snapshot_genexus_input.py "C:\KBs\ExternalProject" --json
python utilitarios/catalogar_objetos_genexus.py "c:\caminho\arquivo.xpz" --json
python utilitarios/planejar_mudanca_genexus.py "c:\caminho\arquivo.xpz" --intent-file intent.json --json
python utilitarios/planejar_mudanca_genexus.py "c:\caminho\arquivo.xpz" --request-text "Troque o source de GenericLoadRoutine para msg('novo');" --json
python utilitarios/aplicar_mudanca_xpz.py "c:\caminho\arquivo.xpz" --plan-file plan.json --out artefatos/exportacoes/saida.xpz --rollback-out artefatos/exportacoes/rollback.xpz --bundle-dir artefatos/exportacoes/bundle --json
python utilitarios/aplicar_mudanca_xpz.py "c:\caminho\arquivo.xpz" --plan-file plan.json --out artefatos/exportacoes/saida.xpz --rollback-out artefatos/exportacoes/rollback.xpz --bundle-dir artefatos/exportacoes/bundle --real-cert-config artefatos/relatorios/real-cert.json --json
python utilitarios/validar_mudanca_genexus.py "c:\caminho\antes.xpz" "c:\caminho\depois.xpz" --plan-file plan.json --json
python utilitarios/validar_mudanca_genexus.py "c:\caminho\antes.xpz" "c:\caminho\depois.xpz" --plan-file plan.json --bundle-dir artefatos/exportacoes/bundle --real-cert-config artefatos/relatorios/real-cert.json --json
python utilitarios/comparar_snapshots_genexus.py "c:\caminho\antes.xpz" "c:\caminho\depois.xpz" --json
python utilitarios/inspect_xpz.py "c:\caminho\arquivo.xpz"
python utilitarios/analyze_aurora_erp_xpz.py "c:\caminho\ExternalProject.xpz"
python utilitarios/ingestar_docs_oficiais.py --json
python utilitarios/buscar_docs_oficiais.py --query "Business Component" --json
python utilitarios/buscar_docs_oficiais.py --query "menu" --framework-role menu_gam_bridge --compatibility gam --json
python utilitarios/verificar_perfis_genexus.py --json
python utilitarios/validar_contratos_workspace.py --json
python utilitarios/exportar_catalogo_workspace.py --stack all --json
```

Utilitario especializado suportado:

```powershell
python utilitarios/gerar_xpz_ficha_cadastral_parceiro.py --source-xml origem.xml --out artefatos/exportacoes/generic-entity-export.xpz
```

Esse gerador e suportado pelo workspace como utilitario especializado de GeneXus/XPZ. Ele nao faz parte do nucleo universal `KB/XPZ`, mas entra como ferramenta oficial para empacotamento incremental de um caso recorrente.

Regras operacionais do fluxo `XPZ-first`:

- Se `--bundle-dir` for omitido, o bundle padrao vai para `artefatos/exportacoes/<nome>-<hash>-bundle` dentro do workspace.
- `--out`, `--rollback-out` e `--bundle-dir` devem ficar dentro do workspace.
- `--out` e `--rollback-out` nunca podem reutilizar o mesmo caminho do XPZ de entrada nem colidir entre si.

Schema minimo do harness local de certificacao real (os comandos abaixo sao exemplos ilustrativos; o usuario deve fornecer seus proprios scripts de import e build):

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

Placeholders suportados no `real-cert.json`:

- `{before_path}`
- `{after_path}`
- `{bundle_dir}`
- `{changed_families_csv}`
- `{changed_framework_roles_csv}`
- `{proof_class}`

## Verificacao

```powershell
python utilitarios/validar_contratos_workspace.py --json
python -m unittest discover -s testes -v
```

O comando acima continua sendo a prova local de referencia da suite. A contagem total de testes pode variar conforme o workspace evolui; o que vale como criterio e a execucao limpa do comando completo.

Checks deterministicos do repositorio tambem passam a ter uma trilha versionada em `.github/workflows/ci.yml`. Validacoes dependentes de `KB` real, ambiente GeneXus e import/build continuam sendo complementares e locais.

## Ultimas melhorias

O pacote mais recente endureceu a base apos a rodada de code review e da auditoria completa do workspace:

- parser de `model.ini` mais confiavel para associar `MODEL` e `DataStores`
- leitura de XPZ com suporte a encoding declarado no XML
- scripts em `habilidades-em-preparacao/genexus-xpz-dadoscarga/utilitarios/` sao wrappers finos que delegam na implementacao canonica em `utilitarios/`
- reduz `utilitarios/genexus_platform.py` de ~2985 para 1570 linhas extraindo `genexus_platform_planning.py`, `genexus_platform_mutation.py`, `genexus_platform_validation.py`, `genexus_platform_io.py` e `genexus_platform_docs.py`, mantendo o modulo principal como fachada publica com re-exports retrocompativeis
- contrato editorial do portal padronizado e coberto por testes de regressao
- validacao de caminho do modulo de autoria endurecida contra escapes por prefixo textual
- catalogo `wwp` corrigido para classificar objetos `*WW` como `workwithplus`
- curadoria `wwp` reduzida para exemplares ancora e rotas curtas de estudo
- todas as `SKILL.md` agora seguem front matter contratual com metadata estruturada
- o portal inteiro passou a declarar `stack_profile` de forma coerente com o volume
- validacao e exportacao do workspace agora usam `utilitarios/validar_contratos_workspace.py` e `utilitarios/exportar_catalogo_workspace.py`
- a anonimizacao passou a valer para toda a superficie publica do projeto, incluindo stdout, JSON e dossies derivados
- a plataforma universal `KB/XPZ` entrou na fase forte com IR canonica, snapshot unificado, evidence pack de `KB`, planner por `intent.json` ou linguagem natural, bundle completo de mutacao e diff semantico por familia
- o corpus oficial agora nasce de um manifest versionado, resolve `reference_topics` do catalogo forte, expõe `doc_id`, gera `chunks`/`indexes` e pode ser consultado localmente por `buscar_docs_oficiais.py`
- `python utilitarios/validar_contratos_workspace.py --json` passou a validar tambem as projeções humanas do corpus, evitando drift silencioso entre o manifest canonico e os catalogos humanos do portal
- snapshots de `KB` agora anunciam cobertura estrutural de forma honesta, sem inflar suporte semantico
- o bundle `XPZ-first` agora inclui `bundle-manifest.json` com checksums, `input_snapshot_ref`, `output_snapshot_ref` e trilha minima de auditoria
- os CLIs de `plan`, `validate` e `compare` agora publicam schema version explicita, e o `apply` falha com codigo de saida nao zero quando a validacao ou a prova estrutural falham
- o `apply` agora bloqueia saida fora do workspace, colisao entre `input/out/rollback` e envia o bundle padrao para `artefatos/exportacoes/`
- os CLIs de `KB` agora aceitam `--json` em stdout, devolvem erro amigavel sem traceback cru e publicam contexto de navegacao mais rico para handoff em `XPZ`
- a mutacao de `Description` em `XPZ` foi alinhada ao atributo canonico do objeto
- os wrappers dos CLIs novos passaram a retornar erros amigaveis sem traceback cru
- o planner agora aceita `intent.json` e tambem pedidos em linguagem natural com bloqueio explicito de ambiguidade
- a mutacao `XPZ-first` agora gera bundle completo com `output.xpz`, `rollback.xpz`, `resolved-plan.json`, `diff.json`, `validation-report.json` e `certification-report.json`
- a certificacao real por import/build agora tem harness local configuravel por `--real-cert-config` ou `CURSOR_GENEXUS_REAL_CERT_CONFIG`, promovendo a `proof_class` para `certified_real_import` ou `certified_real_build` quando o ambiente GeneXus esta preparado
- a validacao agora trata `target_resolved` e `request_consistency` de forma mais honesta quando o alvo do plano nao existe ou nao muda
- o diff passou a expor delta semantico por familia e mudancas de papeis de framework
- snapshots de `KB` agora carregam `evidence_pack`, `candidate_targets`, compatibilidade e limites operacionais explicitos
- o corpus oficial agora gera `knowledge_packs` e a busca local aceita filtros por `framework_role` e `compatibility`
- a suite automatizada segue como criterio de validacao oficial via `python -m unittest discover -s testes -v`, sem fixar contagem no texto principal

Resumo desta rodada:
- [CHANGELOG.md](CHANGELOG.md)
- [documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md](documentacao/analises/2026-04-08-auditoria-completa-do-repositorio.md)
- [documentacao/analises/2026-04-08-catalogo-workspace-contratual.md](documentacao/analises/2026-04-08-catalogo-workspace-contratual.md)
- [documentacao/analises/2026-04-08-plataforma-universal-kb-xpz.md](documentacao/analises/2026-04-08-plataforma-universal-kb-xpz.md)

## Regras importantes

- nao escreva em `C:\KBs\ExternalProject`
- use o workspace atual como unica area de saida
- preserve `ExternalProject` e `ExternalProject` como unicos identificadores publicos dos clientes
- separe fatos, inferencias e limites
- privilegie fontes oficiais para GeneXus, GAM, K2BTools e WorkWithPlus

## GitHub e artefatos

O repositorio versiona documentacao, skills, utilitarios, testes e artefatos de referencia selecionados.
Saidas geradas localmente, temporarios e exports mutaveis ficam ignorados por padrao no Git.
Em especial, a maior parte de `artefatos/relatorios/` e `artefatos/exportacoes/` deve ser tratada como evidencia local regeneravel, nao como conteudo garantido de um checkout limpo.
