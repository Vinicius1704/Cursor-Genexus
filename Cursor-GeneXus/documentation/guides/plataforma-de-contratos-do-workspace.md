# Plataforma de Contratos do Workspace

## Objetivo

Definir os contratos editoriais e tecnicos que mantem o repositorio generico, validavel e seguro para uso humano e por agentes.

## Regras universais

- nao versionar memoria derivada de KBs ou XPZs de terceiros
- exigir caminho explicito para entradas externas
- concentrar saidas temporarias em `artifacts/temporary`
- manter documentacao generica, por stack e por workflow
- validar skills, portal e referencias antes de publicar mudancas
- validar tambem `README.md`, `templates/README.md` e o nucleo editorial com `python utilities/workspace_contracts.py`

## Separacao de camadas

- `documentation/guides`: regras permanentes do workspace
- `documentation/guides/estado-operacional-atual-do-projeto.md`: mapa detalhado do que esta utilizavel hoje, com comandos, gates, limites e validacoes esperadas
- `documentation/genexus-portal`: navegacao humana por stack e fluxo
- `documentation/analyses`: apenas consolidacoes internas e genericas
- `documentation/references`: manifestos, catalogos e bases oficiais estaveis
- `documentation/superpowers`: apoio interno de processo sem historico externo
- `templates`: templates XML versionados para autoria programatica
- `utilities`: utilitarios Python e wrappers CLI versionados
- `tests`: suite deterministica e fixtures sinteticos
- `artifacts/exports`: bundles locais de mutacao e validacao
- `artifacts/reports`: relatorios e corpus gerados localmente
- `artifacts/temporary`: saidas descartaveis

## Mecanismos de padronizacao

- `utilities/workspace_contracts.py`: valida front matter, links, referencias, linguagem editorial, projecoes humanas do manifesto oficial e auditoria estrutural XPZ
- `tests/test_dual_authoring_tools.py`: protege a estrutura generica do portal, skills e contratos
- `tests/test_compose_and_validate_xpz.py`: protege utilitarios e templates usados no fluxo XPZ

O guia de estado operacional deve permanecer linkado a partir de `README.md`, `AGENTS.md`, `documentation/README.md`, `documentation/guides/README.md`, Knowledge Layer e trilha XPZ. Se a superficie publica mudar, atualize primeiro os comandos reais e testes; depois atualize esse guia para refletir o novo estado verificavel.

## Contrato XPZ Executavel Com Gates

- `documentation/references/genexus-xpz-scripts-manifest.json` deve cobrir os 132 scripts remotos de topo e 6 scripts de manutencao do snapshot `b00e213f09710cdd2ad5799adc95b3b4a0fb82b6`.
- Cada script remoto precisa ter um modo de absorcao: `python_engine`, `local_xml_gate`, `real_msbuild_gate`, `doc_generation` ou `synthetic_fixture_only`.
- `utilities/xpz_external_automation.py msbuild-plan` continua sem execucao e sempre declara `will_execute: false`.
- `utilities/xpz_external_automation.py msbuild-run` e dry-run por padrao; execucao real exige `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, paths explicitos, working directory seguro e log JSON.
- `import`, `build-all`, `consistency --fix` e qualquer reorg exigem backup/aprovacao adicionais.
- Logs, reports e saidas reais dentro do repo devem ficar sob `artifacts/temporary`; dados reais de KB externa nao entram em fixtures versionadas.

## Regra de versionamento para artifacts

As pastas `artifacts/exports`, `artifacts/reports` e `artifacts/temporary` existem como raizes operacionais do workspace, mas apenas `.gitkeep` deve permanecer rastreado por padrao. Bundles, relatorios e derivados reais sao saida local.

Em Windows, `artifacts/temporary` pode conter diretorios ignorados pelo Git com permissao ruim, lock temporario ou handle externo. Isso nao altera o contrato versionado. Se for necessario limpar, resolva somente alvos explicitamente dentro de `artifacts/temporary` e nunca use essa pasta como memoria permanente.

## Regra de ouro

Se um aprendizado so faz sentido porque veio de uma KB ou XPZ externa especifica, ele nao deve ser salvo como memoria estrutural do repositorio.
