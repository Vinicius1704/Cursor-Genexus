# Cursor-GeneXus

Workspace read-only para estudo, documentacao e analise de KBs e XPZs GeneXus, com portal tecnico em PT-BR, utilitarios de inspecao, skills operacionais e base de referencia sobre GeneXus, GAM, K2BTools e WorkWithPlus. Usa `ExternalProject` e `ExternalProject` como pseudonimos operacionais dos clientes analisados, com foco em estudo seguro, segregacao de stack, reutilizacao, privacidade e contratos estruturais para humanos e agentes.

## Visao geral

Este repositorio organiza uma plataforma de aprendizado e operacao para GeneXus centrada em quatro camadas:

- documentacao enciclopedica em PT-BR
- utilitarios Python para leitura e triagem read-only
- skills operacionais para orientar analise futura
- contratos, validadores e catalogos para manter o workspace coerente

Nesta rodada, o workspace tambem ganhou a primeira fundacao da plataforma universal de KB/XPZ:

- snapshot unificado para `KB`, `XPZ` e diretorios mistos
- catalogo universal de objetos com catalogo forte em `XPZ`, com classificacao, evidencia semantica, papeis de framework e capacidade de mutacao separados
- planner deterministico de mudanca
- aplicacao `XPZ-first` com rollback
- diff estrutural com tags semanticas limitadas e validacao pos-mudanca com pos-condicoes controladas
- corpus local forte de documentacao oficial, com manifest canonico, indices semanticos, chunks locais e busca offline para agentes

O diretorio `C:\KBs\ExternalProject` e tratado como fonte somente leitura. Toda escrita acontece apenas dentro deste workspace.
Como regra de produto, `KB` permanece superficie de leitura e suporte. Ele orienta descoberta de contexto, stack, navegacao e evidencia, mas nao e superficie de escrita. O artefato canonico para leitura profunda, criacao, mutacao, diff e validacao editavel continua sendo `XPZ`.

O catalogo universal passou a tratar quatro dimensoes distintas:

- `tipo declarado`: o tipo resolvido a partir de `Dependencies`, namespaces ou fallback controlado
- `familia semantica`: a classificacao GeneXus base do objeto em `XPZ`
- `papel de framework`: a camada adicional de `GAM`, `K2BTools` ou `WorkWithPlus` quando a evidencia confirma essa leitura
- `capacidade de mutacao`: o que pode ser alterado com seguranca no `XPZ`, sem confundir editabilidade com entendimento

`ExternalProject` e `ExternalProject` sao a fronteira publica de privacidade do workspace. Documentacao, codigo versionado, fixtures, stdout e JSON gerado pelos utilitarios devem expor apenas esses aliases. Quando um caminho local real for necessario para execucao, ele deve entrar apenas por variavel de ambiente como `CURSOR_GENEXUS_AURORA_ERP_KB_DIR` ou `CURSOR_GENEXUS_BOREAL_KB_DIR`, nunca como identidade publicada.

## Estrutura principal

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
  - manifest canônico em `documentacao/referencias/corpus-docs-oficiais-manifest.json`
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

Todos os scripts atuais usam apenas a biblioteca padrao do Python.

```powershell
python utilitarios/inspect_genexus_kb.py "C:\KBs\ExternalProject"
python utilitarios/search_nav_objects.py "C:\KBs\ExternalProject" --query "WWPedido" --kind wwp --json
python utilitarios/snapshot_genexus_input.py "C:\KBs\ExternalProject" --json
python utilitarios/catalogar_objetos_genexus.py "c:\caminho\arquivo.xpz" --json
python utilitarios/planejar_mudanca_genexus.py "c:\caminho\arquivo.xpz" --intent-file intent.json --json
python utilitarios/aplicar_mudanca_xpz.py "c:\caminho\arquivo.xpz" --plan-file plan.json --out saida.xpz --rollback-out rollback.xpz --json
python utilitarios/validar_mudanca_genexus.py "c:\caminho\antes.xpz" "c:\caminho\depois.xpz" --plan-file plan.json --json
python utilitarios/comparar_snapshots_genexus.py "c:\caminho\antes.xpz" "c:\caminho\depois.xpz" --json
python utilitarios/inspect_xpz.py "c:\caminho\arquivo.xpz"
python utilitarios/analyze_aurora_erp_xpz.py "c:\caminho\ExternalProject.xpz"
python utilitarios/ingestar_docs_oficiais.py --json
python utilitarios/buscar_docs_oficiais.py --query "Business Component" --json
python utilitarios/verificar_perfis_genexus.py --json
python utilitarios/validar_contratos_workspace.py --json
python utilitarios/exportar_catalogo_workspace.py --stack all --json
```

## Verificacao

```powershell
python utilitarios/validar_contratos_workspace.py --json
python -m unittest discover -s testes -v
```

## Ultimas melhorias

O pacote mais recente endureceu a base apos a rodada de code review e da auditoria completa do workspace:

- parser de `model.ini` mais confiavel para associar `MODEL` e `DataStores`
- leitura de XPZ com suporte a encoding declarado no XML
- wrappers da skill `genexus-xpz-dadoscarga` alinhados com os scripts canonicos da raiz
- contrato editorial do portal padronizado e coberto por testes de regressao
- validacao de caminho do modulo de autoria endurecida contra escapes por prefixo textual
- catalogo `wwp` corrigido para classificar objetos `*WW` como `workwithplus`
- curadoria `wwp` reduzida para exemplares ancora e rotas curtas de estudo
- todas as `SKILL.md` agora seguem front matter contratual com metadata estruturada
- o portal inteiro passou a declarar `stack_profile` de forma coerente com o volume
- validacao e exportacao do workspace agora usam `utilitarios/validar_contratos_workspace.py` e `utilitarios/exportar_catalogo_workspace.py`
- a anonimizacao passou a valer para toda a superficie publica do projeto, incluindo stdout, JSON e dossies derivados
- a plataforma universal `KB/XPZ` ganhou IR canonica, snapshot unificado, planner, aplicacao XPZ, diff/validacao com pos-condicoes controladas e corpus local forte de docs oficiais
- o corpus oficial agora nasce de um manifest versionado, resolve `reference_topics` do catalogo forte, expõe `doc_id`, gera `chunks`/`indexes` e pode ser consultado localmente por `buscar_docs_oficiais.py`
- `python utilitarios/validar_contratos_workspace.py --json` passou a validar tambem as projeções humanas do corpus, evitando drift silencioso entre o manifest canônico e os catálogos humanos do portal
- snapshots de `KB` agora anunciam cobertura estrutural de forma honesta, sem inflar suporte semantico
- a mutacao de `Description` em `XPZ` foi alinhada ao atributo canonico do objeto
- os wrappers dos CLIs novos passaram a retornar erros amigaveis sem traceback cru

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
