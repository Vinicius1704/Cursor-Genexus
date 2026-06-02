---
id: xpz-delta-only-import-package
card_type: concept
kb_scope: xpz
confidence: confirmed
topics:
  - xpz
  - package
  - delta
skills:
  - genexus-xpz-builder
  - genexus-xpz-msbuild-import-export
source_paths:
  - xpz-builder/SKILL.md
  - scripts/New-XpzImportPackage.ps1
---
# XPZ Delta-Only Import Package

## Summary

Build XPZ import packages as explicit deltas: only created or materially changed objects plus the minimum dependencies needed by those objects.

## Agent use

- Recommended skills: genexus-xpz-builder, genexus-xpz-msbuild-import-export
- Topics: xpz, package, delta
- Use this card before acting when the task mentions: gerar XPZ, criar XPZ, import_file, ObjectList, IncludeItems, ImportKBInformation=false, exportar pacote

## Guardrails

- pacote XPZ deve ser delta-only
- nao incluir KnowledgeBase, Version, Environment, Attributes globais ou objetos inalterados
- export MSBuild deve ter ObjectList explicito e ReferenceType=Minimal
- import MSBuild deve ter IncludeItems ou ObjectList e ImportKBInformation=false
- preview/dry-run nao prova importacao, specify, build ou runtime

## Agent actions

- declarar inventario de objetos criados ou alterados
- bloquear pacote se o inventario estiver vazio ou amplo demais
- revisar XPZ candidato procurando metadata global indevida
- planejar import-preview antes de import real

## Source paths

- `xpz-builder/SKILL.md`
- `scripts/New-XpzImportPackage.ps1`
