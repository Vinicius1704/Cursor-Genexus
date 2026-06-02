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
  - ../../documentation/guides/xpz-end-to-end-operational-playbook.md
  - ../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
relacionados:
  - ../genexus-xpz-workflow/SKILL.md
  - ../genexus-xpz-reader/SKILL.md
  - ../genexus-authoring-foundations/SKILL.md
  - ../genexus-validation-and-gxtest/SKILL.md
maturidade: audited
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
- Ao editar WorkWithForWeb CDATA ou UCW/FileUpload, desde que a ancora estrutural venha do XML oficial

## Primary references

- [Trilha XPZ v10](../../documentation/genexus-portal/v10-xpz-platform-track/README.md)
- [Analise curatorial XPZ](../../documentation/analyses/2026-04-29-gxbrasil-xpz-platform-curation.md)
- [Templates GeneXus](../../templates/README.md)

## Workflow

1. Use `genexus-xpz-reader` para levantar header, Dependencies, Parts e objetos de referencia.
2. Trate o pacote de importacao como delta: inclua somente objetos novos ou materialmente alterados e as dependencias minimas desses objetos.
3. Use a referencia da mesma KB para obter `KMW`, `Source/@kb`, GUIDs de tipo e Parts; nao copie `KnowledgeBase`, filhos `Version`/`Environment` de `Source`, catalogo global `Attributes` nem Dependencies nao usadas pelo delta.
4. Escolha template ou objeto base compativel com a familia a ser criada.
5. Declare o bloco primario da mudanca e abra blocos adjacentes apenas por dependencia funcional explicita.
6. Declare variaveis usadas no Source e preserve CDATA.
7. Em WorkWithForWeb, ancore `CDATA` por `selection`, `tab code` ou grid especifico; nao use busca generica por `<actions>`.
8. Em UCW/FileUpload, confirme `gxControlType`, `FileUploadData`, `AttCollection=True` e eventos suportados pelo XML alvo.
9. Antes de gerar `import_file.xml`, separe XML bem-formado de Source provavelmente importavel.
10. Se houver XML local com Source materialmente alterado, use o gate sanitizado de SourceSanity quando disponivel e trate falha como bloqueio.
11. Antes de gravar pacote `NomeCurto_GUID_YYYYMMDD_nn`, execute gate deterministico de colisao quando houver wrapper local; em colisao, aborte e use apenas a sugestao de `nn` livre retornada pelo gate.
12. Para `Transaction`, valide coerencia entre `Structure`, `Rules`, `Events` e sinais de Business Component.
13. Para `Procedure` de relatorio, carregue a referencia `05b`, mantenha `parm(...)` em `Rules`, fluxo procedural em `Source`, preserve `CDATA` literal e valide coerencia `printBlock`/`RPT_INTERNAL_NAME` no layout.
14. Monte o pacote com utilitarios locais como `compose_xpz.py` e valide diferencas com `genexus_platform.py validate`.
15. Documente o que foi validado: XML, SourceSanity, colisao de pacote, envelope de importacao, estrutura, diffs e riscos remanescentes.

## Guardrails

- Nunca inventar GUIDs de KB, versao, objeto, tipo de objeto ou Part.
- Nunca empacotar propriedades globais de `KnowledgeBase`, `Version`, `Environment` ou inventario completo de `Attributes` para importacao delta.
- Nunca incluir objeto ou atributo apenas porque existe na KB; inclua somente o que foi criado, alterado ou exigido como dependencia minima do delta.
- Nunca chamar um XPZ de "pronto para producao" sem importacao e build reais fora do workspace.
- Nao misturar templates sanitizados com dados reais de KB em area versionada.
- Nao substituir o papel da revisao GeneXus: este fluxo prepara pacote, nao garante runtime.
- Nao usar XML bem-formado como prova de Source importavel.
- Nao sobrescrever pacote existente com o mesmo prefixo de frente e mesmo `nn`.
- Nao substituir `Test-*KbPackageCollision.ps1` por raciocinio manual quando o wrapper existir.
- Nao empacotar `Procedure` de relatorio com `Source` e `Rules` misturados, `CDATA` escapado indevidamente ou layout sem `PrintBlock` correspondente.
- Nao ampliar revisao para o objeto inteiro sem transicao de bloco justificada.
- Nao editar WorkWithForWeb por regex ampla de `<actions>`; preserve a hierarquia real de CDATA.
- Nao assumir que todo FileUpload usa o mesmo evento ou contrato UCW sem conferir `gxControlType` no XML oficial.
- Nao tratar envelope `import_file.xml` como prova de importacao.

## Outputs

- XPZ derivado ou XML pronto para empacotamento
- Relatorio de diferenca antes/depois
- Lista de validacoes locais e validacoes externas pendentes

## Handoff

- Para validar sintaxe GeneXus, use `genexus-authoring-foundations`.
- Para erro de compilacao ou importacao, use `genexus-validation-and-gxtest`.
- Para sincronizar XML exportado de volta ao arquivo oficial, use `genexus-xpz-sync`.
