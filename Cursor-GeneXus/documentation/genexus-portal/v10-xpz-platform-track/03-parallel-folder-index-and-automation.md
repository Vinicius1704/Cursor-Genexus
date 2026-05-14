---
id: v10-xpz-parallel-folder-index-and-automation
titulo: Pasta Paralela Indice E Automacao
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
confianca_maxima: confirmado
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md
  - ../../guides/kb-intelligence-local-playbook.md
tags:
  - portal
  - generic
  - xpz
  - kbintelligence
  - automation
---

# Pasta Paralela Indice E Automacao

A pasta paralela existe para impedir que leitura, sync, indice e automacao toquem a KB real por acidente. Ela deve ter gate antes de qualquer consulta derivada ou rotina recorrente.

## Gate operacional

O gate confirma que a pasta alvo parece ser a area operacional esperada, que os subdiretorios existem e que a entrada de XPZ/XML esta no lugar certo. Se o gate falhar, a proxima acao e corrigir a estrutura, nao consultar XML ou SQLite por atalho.

Estrutura minima recomendada para fluxos com indice:

```text
ParallelRoot/
  xpz/
  xml/
  ObjetosDaKbEmXml/
  KbIntelligence/
  logs/
  kb-source-metadata.md
```

Essa estrutura e operacional, nao versionada, quando representar KB real.

## Indice derivado

`genexus-xpz-index-triage` depende conceitualmente de `genexus-xpz-kb-parallel-setup`. A consulta so deve acontecer depois do gate, e ausencia no indice deve ser tratada como sinal, nao como prova absoluta.

O motor local para o indice e `utilities/genexus_kb_intelligence.py`. O contrato completo fica em [kb-intelligence-local-playbook](../../guides/kb-intelligence-local-playbook.md).

Sequencia curta:

```bash
python utilities/genexus_kb_intelligence.py build --input ParallelRoot/ObjetosDaKbEmXml --input-kind source-root --output-path ParallelRoot/KbIntelligence/kb-intelligence.sqlite --source-metadata-path ParallelRoot/kb-source-metadata.md
python utilities/genexus_kb_intelligence.py query --index-path ParallelRoot/KbIntelligence/kb-intelligence.sqlite --query index-metadata --format text
```

Se o schema estiver ausente/incompativel ou os timestamps explicitos indicarem drift, a resposta correta e rebuild ou sync, nao busca ampla.

## MSBuild e daemon

MSBuild/headless e daemon sao adaptadores externos auditados localmente. O workspace gera plano por `xpz_external_automation.py`; `msbuild-run` opera em dry-run por padrao com `will_execute: false`, e execucao MSBuild real so entra quando o usuario aprova `--execute --approval-token I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION`, paths explicitos, working directory seguro, log JSON e gates de backup/reorg. Registro no Task Scheduler segue apenas planejado com `will_register_task: false` ate aprovacao externa separada.

## Skills principais

Use [genexus-xpz-kb-parallel-setup](../../../skills-in-preparation/genexus-xpz-kb-parallel-setup/SKILL.md), [genexus-xpz-index-triage](../../../skills-in-preparation/genexus-xpz-index-triage/SKILL.md), [genexus-xpz-msbuild-import-export](../../../skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md) e [genexus-xpz-daemon](../../../skills-in-preparation/genexus-xpz-daemon/SKILL.md).
