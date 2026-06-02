# Auditoria Estrutural do Workspace

## Objetivo

Registrar o estado organizacional atual do `Cursor-GeneXus` depois da assimilacao XPZ e da promocao da trilha XPZ para auditoria estrutural local.

Esta analise e generica: ela descreve pastas, contratos e mecanismos do proprio workspace, sem inventario de KB ou XPZ externo.

## Resultado

O workspace esta padronizado e organizado para uso recorrente por humanos e agentes. A superficie versionavel esta separada da superficie efemera, e os validadores automatizados cobrem front matter, links, referencias, linguagem editorial, corpus oficial, Knowledge Layer e auditoria XPZ.

Resumo atual:

- `19` skills em `skills-in-preparation/`
- `60` documentos do portal GeneXus
- `121` cards na GeneXus Knowledge Layer
- `88` fichas remotas curadas do snapshot XPZ
- `24` templates PowerShell XPZ sanitizados
- `10` skills XPZ com maturidade `audited`
- `9` skills nao XPZ ou complementares com maturidade `operational`
- `0` skills em `seed`

## Mapa por pasta

| Pasta | Papel | Estado |
|-------|-------|--------|
| `.cursor/rules/` | Regras AI permanentes do workspace | Padronizada com 4 rules |
| `.github/workflows/` | CI de contratos e testes | Padronizada com validacao Windows |
| `artifacts/exports/` | Bundles locais de mutacao e validacao | Gitignorada; somente `.gitkeep` versionado |
| `artifacts/reports/` | Relatorios e corpus gerados localmente | Gitignorada; somente `.gitkeep` versionado |
| `artifacts/temporary/` | Scratchpads, derivados efemeros e entradas temporarias | Gitignorada; somente `.gitkeep` versionado |
| `documentation/` | Superficie humana: portal, guias, referencias, analises e knowledge layer | Padronizada e validada por contrato |
| `skills-in-preparation/` | Skills operacionais para agentes | Padronizada com front matter e secoes obrigatorias |
| `templates/` | Templates XML e PowerShell sanitizados | Padronizada; exemplos revisaveis, nao comandos oficiais |
| `tests/` | Testes unitarios, contratuais e fixtures sinteticos | Padronizada; sem dados reais |
| `utilities/` | Utilitarios Python e wrappers CLI | Padronizada; comandos versionados ficam aqui |

`scripts/` pode existir localmente, mas nao possui superficie versionada no estado atual. Scripts operacionais do workspace ficam em `utilities/`; exemplos PowerShell ficam em `templates/powershell/xpz-platform/`.

## Contratos ativos

- `python utilities/workspace_contracts.py`: valida skills, portal, referencias, linguagem editorial, docs oficiais e auditoria XPZ.
- `python utilities/genexus_knowledge.py validate`: valida cards, manifesto XPZ e cobertura dos Markdown remotos.
- `python -m unittest discover -s tests`: executa a suite deterministica.
- Parser PowerShell local: valida que todos os exemplos `.ps1` continuam parseaveis.
- `git diff --check`: bloqueia problemas de whitespace antes de handoff.

## Organizacao XPZ

A trilha XPZ agora esta em estado auditado local:

- `genexus-xpz-workflow`
- `genexus-xpz-reader`
- `genexus-xpz-builder`
- `genexus-xpz-sync`
- `genexus-xpz-doc-builder`
- `genexus-xpz-kb-parallel-setup`
- `genexus-xpz-index-triage`
- `genexus-xpz-msbuild-import-export`
- `genexus-xpz-msbuild-build`
- `genexus-xpz-daemon`

A auditoria XPZ confirma playbook, templates sanitizados, manifesto de scripts, planos/dry-runs gated, maturidade declarada e consumo pelo catalogo. Ela nao substitui sucesso funcional de importacao, especificacao, reorg, build, runtime, watcher real ou registro real de Task Scheduler; execucao MSBuild/GeneXus so e permitida por `msbuild-run --execute` com token, paths, log JSON e gates de backup/reorg.

Atualizacao posterior: a rodada `b00e213f09710cdd2ad5799adc95b3b4a0fb82b6` elevou o manifesto para 132 scripts remotos de topo e 6 scripts de manutencao, mantendo a mesma politica de curadoria segura.

## Observacao sobre artifacts

A pasta `artifacts/temporary/` e o lugar correto para derivados efemeros. Em Windows, testes ou ferramentas externas podem deixar diretorios temporarios ignorados pelo Git com permissao ruim ou handle preso. Isso e ruido local, nao superficie versionada. A regra permanente continua: apenas `.gitkeep` deve ser rastreado sob `artifacts/exports/`, `artifacts/reports/` e `artifacts/temporary/`.

## Proximo passo

O proximo ganho real e automatizar um relatorio curto de saude do workspace que rode os validadores principais e gere um resumo descartavel em `artifacts/temporary/`, sem adicionar novo tipo de fonte normativa.
