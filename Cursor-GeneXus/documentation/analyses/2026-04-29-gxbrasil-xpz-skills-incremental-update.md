# Atualizacao Incremental GeneXus XPZ Skills

## Objetivo

Registrar a assimilacao incremental do repositorio publico `GxBrasilNOficial/GeneXus-XPZ-Skills` depois da primeira curadoria local da plataforma XPZ.

## Snapshot

- origem: `https://github.com/GxBrasilNOficial/GeneXus-XPZ-Skills`
- commit anterior assimilado: `dba887f1c0625574a0803cfdb0b8fd84310e5ea9`
- commit atual assimilado: `46b8bcb3e3c65e86941a29aaac4f79bbd8e92d9a`
- data do commit atual: `2026-04-29 13:47:19 -0300`
- contagem de Markdown remotos: `82`

## Comparacao

Nao houve arquivo Markdown novo nem removido. A mudanca relevante foi conteudo em 12 Markdown e scripts PowerShell associados:

- `01e-moldes-sanitizados-core.md`
- `02-regras-operacionais-e-runtime.md`
- `03-risco-e-decisao-por-tipo.md`
- `04-webpanel-familias-e-templates.md`
- `07-open-points-e-checklist.md`
- `08-guia-para-agente-gpt.md`
- `999-ideias-pendentes.md`
- `README.md`
- `xpz-builder/SKILL.md`
- `xpz-kb-parallel-setup/SKILL.md`
- `xpz-msbuild-import-export/SKILL.md`
- `xpz-reader/SKILL.md`

## Assimilacao local

A atualizacao versionada nao espelha os arquivos remotos. Ela transforma as mudancas em conhecimento local:

- `xpz-source-sanity-gate`: separa XML bem-formado de Source provavelmente importavel.
- `xpz-package-round-collision`: impede sobrescrita de rodada `nn` em pacote `import_file`.
- `xpz-functional-block-review`: exige bloco primario, bloco adjacente justificado e conclusao em escopo minimo.
- `xpz-metadata-drift-gate`: trata divergencia entre metadados, indice e memoria local como pendencia operacional.
- `xpz-wwp-import-order`: registra importacao WorkWithPlus em fases controladas.

## Templates

Foram adicionados exemplos sanitizados:

- `templates/powershell/xpz-platform/Test-GeneXusSourceSanity.example.ps1`
- `templates/powershell/xpz-platform/Test-KbSourceSanity.example.ps1`

Esses exemplos nao sao comandos oficiais. Eles servem como base para wrappers locais explicitos.

## Limites

SourceSanity, parse XML, colisao evitada, indice fresco ou importacao WorkWithPlus faseada nao provam importacao, especificacao, build ou runtime. Eles reduzem falso positivo antes de uma validacao real no GeneXus.
