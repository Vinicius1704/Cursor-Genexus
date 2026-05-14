---
id: remote-xpz-msbuild-build-skill-md
card_type: remote_markdown
kb_scope: xpz
confidence: confirmed
topics:
  - xpz
  - msbuild
  - build
  - runtime
  - freshness
  - kb
  - consistency
skills:
  - genexus-xpz-msbuild-build
  - genexus-xpz-msbuild-import-export
  - genexus-validation-and-gxtest
source_paths:
  - xpz-msbuild-build/SKILL.md
---

# Remote Markdown: Xpz Msbuild Build Skill

Curated traceability card for remote Markdown `xpz-msbuild-build/SKILL.md` from the GeneXus XPZ skills snapshot.

## Agent use

- gerar plano/dry-run com will_execute false
- separar specify, generate, build e runtime
- comparar evidencias explicitas de build e runtime
- marcar lacunas antes de handoff
- planejar consistency check diagnostico
- separar erros reparaveis de bloqueios

## Guardrails

- reorg exige aprovacao explicita e nao pode ser efeito colateral
- exitCode 0 nao prova sucesso funcional
- runtime freshness e diagnostico; GeneXus/MSBuild real so por msbuild-run gated
- nao inferir frescor por data solta de arquivo
- modo Fix altera KB e exige aprovacao explicita
- diagnostico nao substitui build nem runtime

## Traceability

- `xpz-msbuild-build/SKILL.md`
