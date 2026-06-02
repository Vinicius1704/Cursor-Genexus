---
id: v10-xpz-conservative-build-and-sync
titulo: Build Conservador E Sync XPZ
tipo: capitulo
stack_profile: generic
frameworks:
  - genexus
fontes_principais:
  - README.md
  - ../../analyses/2026-04-29-gxbrasil-xpz-platform-curation.md
confianca_maxima: confirmado
relacionados:
  - ../../../skills-in-preparation/genexus-xpz-builder/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-sync/SKILL.md
  - ../../../skills-in-preparation/genexus-xpz-doc-builder/SKILL.md
  - ../../../templates/README.md
  - ../../guides/kb-intelligence-local-playbook.md
tags:
  - portal
  - generic
  - xpz
  - sync
  - builder
---

# Build Conservador E Sync XPZ

Autoria XPZ segura depende de uma referencia real da mesma KB. O workspace pode compor, editar e validar estrutura, mas nao deve inventar GUIDs, header ou tipo de Part.

## Build conservador

O fluxo conservador usa um XPZ de referencia para obter compatibilidade estrutural, mas o pacote de importacao e delta-only. Ele preserva apenas o minimo necessario para transporte, como `KMW`, `Source/@kb`, objetos candidatos, identity mapping dos objetos candidatos e dependencias declaradas por esses objetos.

Nao copie `KnowledgeBase`, propriedades de `Version` ou `Environment`, catalogo global `Attributes` nem Dependencies antigas da referencia. Esses blocos ajudam a ler o export, mas incluir tudo no XPZ candidato transforma uma alteracao cirurgica em tentativa de atualizar a KB inteira e aumenta risco de import/build.

Depois aplique uma alteracao pequena, valide o XML gerado e separe o que foi confirmado localmente do que ainda precisa de importacao manual, especificacao ou build.

## Sync

Sync e a ponte entre um XPZ exportado pelo IDE e uma copia operacional. A fonte oficial deve ser declarada em cada execucao, e a copia operacional deve ficar fora da memoria permanente do repositorio quando representar KB real.

Quando o sync alimentar KB Intelligence, o fluxo minimo e:

- materializar XML em pasta paralela, normalmente `ObjetosDaKbEmXml`
- registrar metadata explicita, especialmente `last_xpz_materialization_run_at`
- reconstruir `KbIntelligence/kb-intelligence.sqlite` com `utilities/genexus_kb_intelligence.py build`
- consultar `index-metadata` antes de busca ampla
- validar casos sinteticos quando o indice fizer parte de gate automatizado

O contrato detalhado fica em [kb-intelligence-local-playbook](../../guides/kb-intelligence-local-playbook.md).

## Documentacao derivada

Documentacao pode resumir estrutura, riscos e decisoes genericas. Ela nao deve carregar inventario real, nomes privados ou JSON bruto de analise.

## Skills principais

Use [genexus-xpz-builder](../../../skills-in-preparation/genexus-xpz-builder/SKILL.md), [genexus-xpz-sync](../../../skills-in-preparation/genexus-xpz-sync/SKILL.md) e [genexus-xpz-doc-builder](../../../skills-in-preparation/genexus-xpz-doc-builder/SKILL.md). Os modelos iniciais ficam em [templates](../../../templates/README.md).
