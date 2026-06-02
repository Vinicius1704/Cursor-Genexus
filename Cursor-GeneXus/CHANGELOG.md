# Changelog

## 2026-06-02

- atualiza a documentacao para o repositorio `Vinicius1704/Cursor-Genexus`
- registra `main` como branch default e branch operacional unica
- adiciona guia de repositorio, validacao, publicacao e limpeza de branches
- expande o README externo como porta de entrada para a raiz interna `Cursor-GeneXus/`
- conecta o novo guia aos indices, ao estado operacional e ao guia de agentes
- corrige o composer XPZ para gerar pacote delta-only, sem copiar `KnowledgeBase`, `Version`/`Environment`, `Attributes` globais ou Dependencies antigas da referencia
- detalha o contrato XPZ delta-only em documentacao, skills, scripts PowerShell, cards e Knowledge Layer
- bloqueia planos MSBuild de export sem `ObjectList` e import sem `IncludeItems`/`ObjectList`, mantendo `ImportKBInformation=false` e `ReferenceType=Minimal`
- adiciona gate explicito de permissao para import automatico e build pos-import, com cards JSON, flags CLI e card da Knowledge Layer

## 2026-04-29

- atualiza indices e guias para refletir a superficie atual do workspace
- explicita a validacao documental por `workspace_contracts.py` e testes contratuais
- alinha a documentacao de XPZ com o header estrutural preservado por `compose_xpz.py`
- padroniza a navegacao entre `README`, `documentation/`, `templates/` e `AGENTS.md`
- adiciona a trilha local `v10-xpz-platform-track` e a familia `genexus-xpz-*`
- registra curadoria do remoto `GeneXus-XPZ-Skills` sem versionar copia bruta fora de `artifacts/temporary`
- inclui templates PowerShell sanitizados para pasta paralela, sync, MSBuild e daemon XPZ
- amplia a trilha XPZ com cobertura curada dos Markdown remotos numerados, historicos, README, AGENTS, scripts e SKILL.md
- adiciona a GeneXus Knowledge Layer com cards conceituais, 82 fichas remotas, manifesto, busca e preflight obrigatorio para agentes
- atualiza a Knowledge Layer para o commit remoto `1701a40b91a372613d7035a46dd095a9735f8a94`, assimilando SourceSanity, colisao deterministica de pacote, revisao por blocos, gate de `Procedure` de relatorio, wrappers de metadata/setup audit, drift de metadados e ordem de importacao WorkWithPlus
- adiciona o XPZ End-to-End Operational Playbook e promove `genexus-xpz-kb-parallel-setup`, `genexus-xpz-sync`, `genexus-xpz-index-triage` e `genexus-xpz-doc-builder` para maturidade operacional local
- adiciona auditoria estrutural XPZ em `workspace_contracts.py`, expoe o status no catalogo e promove as nove skills XPZ locais auditaveis para `audited`, incluindo planos seguros para MSBuild/headless e daemon
- adiciona auditoria estrutural do workspace em `documentation/analyses/2026-04-30-workspace-structure-audit.md`, com mapa por pasta, contratos ativos e regra para ruido local em `artifacts/temporary`

## 2026-04-12

- remove memoria persistida de KBs e XPZs de terceiros
- generaliza a documentacao, as skills e os contratos para uso por stack
- reforca validadores para bloquear aliases, dossies e inventarios externos
- consolida a politica de analise efemera por padrao

