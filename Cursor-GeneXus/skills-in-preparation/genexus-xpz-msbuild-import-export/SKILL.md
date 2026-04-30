---
name: genexus-xpz-msbuild-import-export
description: Fluxo experimental e controlado para import/export XPZ via MSBuild ou headless, com probe e logs antes de qualquer acao real.
id: genexus-xpz-msbuild-import-export
titulo: GeneXus XPZ MSBuild Import Export
stack_profile: generic
skill_type: adapter
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/guides/kb-intelligence-local-playbook.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-kb-parallel-setup/SKILL.md
  - ../genexus-xpz-sync/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: seed
tags:
  - genexus
  - xpz
  - msbuild
  - headless
  - experimental
---

# GeneXus XPZ MSBuild Import Export

## Purpose

Orientar importacao e exportacao XPZ via MSBuild ou modo headless como fluxo experimental, sempre com probe, parametros explicitos, logs e aprovacao antes de qualquer operacao que toque uma KB.

## When to use

- Ao validar disponibilidade de MSBuild GeneXus no ambiente local
- Ao preparar import/export controlado para uma KB explicitamente informada
- Ao investigar automacao headless sem torna-la fluxo padrao de producao

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [KB Intelligence Local Playbook](../../documentation/guides/kb-intelligence-local-playbook.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates PowerShell XPZ](../../templates/README.md)

## Workflow

1. Rode somente o probe de ambiente para localizar ferramentas e versoes.
2. Exija parametros explicitos para KB, XPZ, log e modo de execucao.
3. Gere preview ou plano antes de importacao real.
4. Capture logs completos e separe erro de ferramenta, erro de XPZ e erro da KB.
5. Quando houver WorkWithPlus, separar base, aplicacao/pattern e instancias/custom em fases controladas.
6. Encaminhe qualquer pacote gerado para leitura e validacao antes de uso posterior.
7. Se o export gerar entrada para KB Intelligence, entregar para `genexus-xpz-sync` e `genexus_kb_intelligence.py build`; MSBuild nao substitui o motor local de indice.

## Relationship with local KB Intelligence

Os templates PowerShell podem demonstrar probe, export, import e sync, mas nao definem o contrato do SQLite. O contrato local e Python:

```bash
python utilities/genexus_kb_intelligence.py build --input PATH --input-kind auto --output-path PATH
python utilities/genexus_kb_intelligence.py query --index-path PATH --query index-metadata --format text
```

Use logs MSBuild como evidencia de ferramenta. Use `index-metadata` como evidencia do indice. Nao misture os dois estados.

## Guardrails

- Esta skill e experimental e controlada; nao e fluxo padrao para producao.
- Nao executar importacao real sem aprovacao explicita e backup externo.
- Nao embutir caminhos privados em scripts versionados.
- Nao afirmar sucesso se ha apenas log de comando iniciado; confirme resultado final.
- Nao misturar estrutura base WorkWithPlus com instancia de pattern no mesmo raciocinio de importacao.
- Planejar build e classificacao de erros apos cada fase WorkWithPlus.
- Nao promover script oficial remoto ou template local a comando operacional sem revisao propria.
- Nao inferir que export headless bem-sucedido libera triagem ampla; ainda falta gate, metadata e build do indice.

## Outputs

- Diagnostico de ambiente MSBuild/headless
- Plano de import/export com parametros explicitos
- Logs e resumo de resultado ou bloqueio

## Handoff

- Para preparar pasta paralela, use `genexus-xpz-kb-parallel-setup`.
- Para ler XPZ exportado, use `genexus-xpz-reader`.
- Para diagnosticar erro de importacao ou build, use `genexus-validation-and-gxtest`.
