---
name: genexus-xpz-builder
description: Criacao, clonagem e empacotamento conservador de XPZ GeneXus usando referencia real da mesma KB.
id: genexus-xpz-builder
titulo: GeneXus XPZ Builder
stack_profile: generic
skill_type: authoring
kb_scope: xpz
frameworks:
  - genexus
fontes_principais:
  - ../../documentation/genexus-portal/v10-xpz-platform-track/README.md
  - ../../documentation/genexus-knowledge/README.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-reader/SKILL.md
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: operational
tags:
  - genexus
  - xpz
  - builder
  - authoring
  - packaging
---

# GeneXus XPZ Builder

## Purpose

Gerar, clonar ou modificar XPZ de forma conservadora, reaproveitando header, GUIDs e Dependencies extraidos de uma referencia valida da mesma KB e deixando claro o que foi validado localmente.

## When to use

- Ao criar um XPZ novo a partir de um XPZ de referencia
- Ao substituir Source, Events, Rules, Layout ou Structure de um objeto conhecido
- Ao empacotar templates XML do workspace para uma importacao manual posterior

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates GeneXus](../../templates/README.md)

## Workflow

1. Use `genexus-xpz-reader` para levantar header, Dependencies, Parts e objetos de referencia.
2. Extraia os blocos estruturais da mesma KB de destino: `KMW`, `Source`, `KnowledgeBase`, `Attributes` e `Dependencies`.
3. Escolha template ou objeto base compativel com a familia a ser criada.
4. Declare o bloco primario da mudanca e abra blocos adjacentes apenas por dependencia funcional explicita.
5. Declare variaveis usadas no Source e preserve CDATA.
6. Antes de gerar `import_file.xml`, separe XML bem-formado de Source provavelmente importavel.
7. Se houver XML local com Source materialmente alterado, use o gate sanitizado de SourceSanity quando disponivel e trate falha como bloqueio.
8. Antes de gravar pacote `NomeCurto_GUID_YYYYMMDD_nn`, verifique colisao de prefixo e rodada `nn`; em colisao, aborte e sugira o proximo `nn` livre sem gravar.
9. Monte o pacote com utilitarios locais como `compose_xpz.py` e valide diferencas com `genexus_platform.py validate`.
10. Documente o que foi validado: XML, SourceSanity, estrutura, diffs e riscos remanescentes.

## Guardrails

- Nunca inventar GUIDs de KB, versao, objeto, tipo de objeto ou Part.
- Nunca chamar um XPZ de "pronto para producao" sem importacao e build reais fora do workspace.
- Nao misturar templates sanitizados com dados reais de KB em area versionada.
- Nao substituir o papel da revisao GeneXus: este fluxo prepara pacote, nao garante runtime.
- Nao usar XML bem-formado como prova de Source importavel.
- Nao sobrescrever pacote existente com o mesmo prefixo de frente e mesmo `nn`.
- Nao ampliar revisao para o objeto inteiro sem transicao de bloco justificada.

## Outputs

- XPZ derivado ou XML pronto para empacotamento
- Relatorio de diferenca antes/depois
- Lista de validacoes locais e validacoes externas pendentes

## Handoff

- Para validar sintaxe GeneXus, use `genexus-authoring-foundations`.
- Para erro de compilacao ou importacao, use `genexus-validation-and-gxtest`.
- Para sincronizar XML exportado de volta ao arquivo oficial, use `genexus-xpz-sync`.
