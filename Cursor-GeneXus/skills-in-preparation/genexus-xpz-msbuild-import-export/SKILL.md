---
name: genexus-xpz-msbuild-import-export
description: Fluxo controlado e auditado para planejar ou executar com gates import/export XPZ via MSBuild ou headless, com dry-run, approval token, paths, logs e bloqueios.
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
  - ../../documentation/guides/xpz-end-to-end-operational-playbook.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-kb-parallel-setup/SKILL.md
  - ../genexus-xpz-sync/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: audited
tags:
  - genexus
  - xpz
  - msbuild
  - headless
  - external-execution
---

# GeneXus XPZ MSBuild Import Export

## Purpose

Orientar importacao e exportacao XPZ via MSBuild ou modo headless como fluxo controlado e auditado. A skill usa `utilities/xpz_external_automation.py` em dois modos: `msbuild-plan` para plano sem execucao e `msbuild-run` para dry-run padrao ou execucao real somente com `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, parametros explicitos, working directory seguro, log JSON, permissao granular e gates de backup/aprovacao.

## When to use

- Ao validar disponibilidade de MSBuild GeneXus no ambiente local
- Ao preparar import/export controlado para uma KB explicitamente informada
- Ao gerar plano revisavel antes de qualquer execucao externa real
- Ao executar localmente uma operacao real apenas quando o usuario aprovou o gate e forneceu caminhos/logs explicitos

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [KB Intelligence Local Playbook](../../documentation/guides/kb-intelligence-local-playbook.md)
- [XPZ End-to-End Operational Playbook](../../documentation/guides/xpz-end-to-end-operational-playbook.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates PowerShell XPZ](../../templates/README.md)

## Workflow

1. Rode probe/dry-run para localizar ferramentas e validar comando sem abrir ou alterar KB.
2. Gere plano local com `python utilities/xpz_external_automation.py msbuild-plan --operation probe|import-preview|import|export ...`.
3. Para dry-run executavel, use `python utilities/xpz_external_automation.py msbuild-run --operation OP --kb-path PATH --working-directory PATH --log-path PATH ...` sem `--execute`; o resultado deve manter `will_execute: false`.
4. Para `export`, exigir `--object-list` com os objetos criados ou alterados; export amplo fica bloqueado. O projeto gerado deve usar `Objects="$(ObjectList)"`, `DependencyType="ReferencesTo"`, `ReferenceType="Minimal"` e `ExportKBInfo="false"`.
5. Para `import-preview` ou `import`, exigir `--include-item` ou `--object-list` como inventario esperado; o projeto gerado deve usar `ImportType="DifferentObject"`, `ImportKBInformation="false"`, `IncludeItems="$(IncludeItems)"` e `ExcludeItems="$(ExcludeItems)"`.
6. Para execucao real, exigir `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, `--kb-path`, `--working-directory`, `--log-path`, `--xpz-path` quando aplicavel e log sob `artifacts/temporary` quando estiver dentro do repo.
7. Em `import`, exigir `--backup-confirmed`; em qualquer fix/reorg, exigir a flag especifica e evidencia de backup.
8. Em `import` real, exigir tambem `--confirm-automatic-import`; a pergunta deve ser feita ao usuario antes de executar e nunca inferida do contexto.
9. Apos import real concluido, use `next_permission_card` para perguntar se o usuario deseja buildar; nao encadear build automaticamente.
10. Capture logs JSON completos fora da superficie versionada e separe erro de ferramenta, erro de XPZ e erro da KB.
11. Registre `ObjectList`, `IncludeItems`, `ExcludeItems`, `IndexPath` ou `ParallelKbRoot` como `requested_context` do plano; eles nao substituem inventario real, mas uma lista vazia bloqueia pacote delta-only.
12. Classifique exit codes com `documentation/references/msbuild-exit-codes.catalog.json` antes de decidir retry, abort ou validacao externa.
13. Quando houver WorkWithPlus, separar base, aplicacao/pattern e instancias/custom em fases controladas.
14. Encaminhe qualquer pacote gerado para leitura e validacao antes de uso posterior.
15. Se o export gerar entrada para KB Intelligence, entregar para `genexus-xpz-sync` e `genexus_kb_intelligence.py build`; MSBuild nao substitui o motor local de indice.

## Matriz de decisao de permissao

| Situacao | Resposta da skill | Flags/evidencias |
|----------|-------------------|------------------|
| Plano ou dry-run de import | Emitir `permission_cards` com `id=confirm-automatic-import`, `default_response=deny`, `confirmed=false` e `never_infer_from_context=true` | Sem execucao real |
| Usuario pede import automatico | Perguntar explicitamente se autoriza import real da KB/XPZ informada | A resposta afirmativa habilita apenas a tentativa de import |
| Import real | Exigir `--execute`, `--approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, `--backup-confirmed`, `--confirm-automatic-import`, paths e log JSON | Bloquear se qualquer item faltar |
| Import concluido | Retornar `next_permission_card` para `confirm-post-import-build` | Nao executar build na mesma etapa |
| Usuario pede import e build juntos | Separar em duas perguntas sequenciais | `--confirm-post-import-build` so pode ser considerado depois do import concluido |

Permissao de import automatico nao autoriza `build-all`, `specify-generate`, SpecifyAll, GenerateOnly ou SpecifyAndGenerate. O token generico de execucao externa confirma risco operacional, mas nao substitui a pergunta humana especifica registrada nos `permission_cards`.

## Relationship with local KB Intelligence

Os templates PowerShell podem demonstrar probe, export, import e sync, mas nao definem o contrato do SQLite. O contrato local e Python:

```bash
python utilities/genexus_kb_intelligence.py build --input PATH --input-kind auto --output-path PATH
python utilities/genexus_kb_intelligence.py query --index-path PATH --query index-metadata --format text
```

Use logs MSBuild como evidencia de ferramenta. Use `index-metadata` como evidencia do indice. Nao misture os dois estados.

## Guardrails

- O workspace nunca executa por default; dry-run e o estado normal.
- Execucao real dentro do ambiente local so passa por `msbuild-run --execute` com token, paths explicitos, working directory seguro, log JSON e gates aplicaveis.
- Nao executar importacao real sem approval explicito, backup externo e revisao humana.
- Nao executar importacao real sem `--confirm-automatic-import`; token generico nao e permissao de import.
- Nao tratar permissao de import como permissao de build; build pos-import precisa de pergunta separada.
- Nao exportar sem `ObjectList`; export amplo e fora do contrato da trilha XPZ.
- Nao importar com `ImportKBInformation=true`; propriedades globais de KB/Version/Environment nao pertencem a pacote delta.
- Nao tratar `AllObjects` como import seguro; o default local e `DifferentObject` com `IncludeItems`/`ObjectList`.
- Nao embutir caminhos privados em scripts versionados.
- Nao afirmar sucesso se ha apenas log de comando iniciado; confirme resultado final.
- Nao misturar estrutura base WorkWithPlus com instancia de pattern no mesmo raciocinio de importacao.
- Planejar build e classificacao de erros apos cada fase WorkWithPlus.
- Nao promover script oficial remoto ou template local a comando operacional sem revisao propria.
- Nao inferir que export headless bem-sucedido libera triagem ampla; ainda falta gate, metadata e build do indice.

## Outputs

- Diagnostico de ambiente MSBuild/headless
- Plano JSON de import/export com `approval`, `will_execute: false` e parametros explicitos
- Log JSON de `msbuild-run` em dry-run ou execucao real aprovada
- Logs e resumo de resultado ou bloqueio

## Handoff

- Para preparar pasta paralela, use `genexus-xpz-kb-parallel-setup`.
- Para ler XPZ exportado, use `genexus-xpz-reader`.
- Para diagnosticar erro de importacao ou build, use `genexus-validation-and-gxtest`.
