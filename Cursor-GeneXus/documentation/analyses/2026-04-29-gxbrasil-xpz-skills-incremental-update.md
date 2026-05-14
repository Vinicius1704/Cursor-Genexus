# Atualizacao Incremental GeneXus XPZ Skills

## Objetivo

Registrar a assimilacao incremental do repositorio publico `GxBrasilNOficial/GeneXus-XPZ-Skills` depois da primeira curadoria local da plataforma XPZ.

## Snapshot

- origem: `https://github.com/GxBrasilNOficial/GeneXus-XPZ-Skills`
- commit anterior assimilado: `46b8bcb3e3c65e86941a29aaac4f79bbd8e92d9a`
- commit atual assimilado: `1701a40b91a372613d7035a46dd095a9735f8a94`
- data do commit atual: `2026-04-29 23:03:30 -0300`
- contagem de Markdown remotos: `82`
- commits adicionais assimilados nesta rodada: `8`

## Comparacao

Nao houve arquivo Markdown novo nem removido. A mudanca relevante final foi conteudo em Markdown existentes e scripts PowerShell associados:

- `01e-moldes-sanitizados-core.md`
- `02-regras-operacionais-e-runtime.md`
- `03-risco-e-decisao-por-tipo.md`
- `04-webpanel-familias-e-templates.md`
- `05b-procedure-relatorio-familias-e-templates.md`
- `07-open-points-e-checklist.md`
- `08-guia-para-agente-gpt.md`
- `999-ideias-pendentes.md`
- `README.md`
- `xpz-builder/SKILL.md`
- `xpz-kb-parallel-setup/SKILL.md`
- `xpz-msbuild-import-export/SKILL.md`
- `xpz-reader/SKILL.md`

Scripts novos do delta final:

- `scripts/Test-XpzKbMetadataWrapper.ps1`
- `scripts/Test-XpzPackageCollision.ps1`
- `scripts/Test-XpzSetupAudit.ps1`
- `xpz-kb-parallel-setup/examples/Get-KbMetadata.example.ps1`
- `xpz-kb-parallel-setup/examples/Test-KbMetadataWrapper.example.ps1`
- `xpz-kb-parallel-setup/examples/Test-KbPackageCollision.example.ps1`
- `xpz-kb-parallel-setup/examples/Test-KbSetupAudit.example.ps1`

## Assimilacao local

A atualizacao versionada nao espelha os arquivos remotos. Ela transforma as mudancas em conhecimento local:

- `xpz-source-sanity-gate`: separa XML bem-formado de Source provavelmente importavel.
- `xpz-package-round-collision`: impede sobrescrita de rodada `nn` em pacote `import_file`.
- `xpz-functional-block-review`: exige bloco primario, bloco adjacente justificado e conclusao em escopo minimo.
- `xpz-metadata-drift-gate`: trata divergencia entre metadados, indice e memoria local como pendencia operacional.
- `xpz-wwp-import-order`: registra importacao WorkWithPlus em fases controladas.
- `xpz-metadata-wrapper-contract`: valida wrappers locais `Get-*KbMetadata.ps1` contra metadata real documentada.
- `xpz-kb-setup-audit-gate`: consolida auditoria curta de setup sem substituir gates especificos.
- `xpz-report-procedure-packaging-gate`: bloqueia pacote de relatorio quando `CDATA`, `Rules`, `Source` ou layout `PrintBlock` ficam incoerentes.

## Templates

Foram adicionados exemplos sanitizados:

- `templates/powershell/xpz-platform/Test-GeneXusSourceSanity.example.ps1`
- `templates/powershell/xpz-platform/Test-KbSourceSanity.example.ps1`
- `templates/powershell/xpz-platform/Test-XpzKbMetadataWrapper.example.ps1`
- `templates/powershell/xpz-platform/Test-XpzPackageCollision.example.ps1`
- `templates/powershell/xpz-platform/Test-XpzSetupAudit.example.ps1`
- `templates/powershell/xpz-platform/Get-KbMetadata.example.ps1`
- `templates/powershell/xpz-platform/Test-KbMetadataWrapper.example.ps1`
- `templates/powershell/xpz-platform/Test-KbPackageCollision.example.ps1`
- `templates/powershell/xpz-platform/Test-KbSetupAudit.example.ps1`

Esses exemplos nao sao comandos oficiais. Eles servem como base para wrappers locais explicitos.

## Limites

SourceSanity, parse XML, colisao evitada, setup audit, metadata wrapper, indice fresco ou importacao WorkWithPlus faseada nao provam importacao, especificacao, build ou runtime. Eles reduzem falso positivo antes de uma validacao real no GeneXus.

## Atualizacao posterior

Esta analise registra a rodada de 2026-04-29. A cobertura normativa atual foi atualizada depois para o snapshot `5b6c094ac2eb8b8ac5ea01c6d12e03c985ebe85b`, com 88 Markdown remotos. Essa rodada posterior adiciona os renames para `historico/kb-intelligence/...`, WorkWithWeb CDATA, UCW `gxControlType`, guia metodologico KB Intelligence, `xpz-msbuild-build`, `xpz-skills-setup` e os templates seguros de build/specify/generate, runtime freshness, KB consistency, transaction coherence, import envelope, wrapper inventory e watcher.
