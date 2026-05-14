---
id: remote-xpz-kb-parallel-setup-skill-md
card_type: remote_markdown
kb_scope: xpz
confidence: confirmed
topics:
  - xpz
  - gate
  - parallel-folder
  - kb-intelligence
  - metadata
  - wrapper
  - inventory
skills:
  - genexus-xpz-kb-parallel-setup
  - genexus-xpz-index-triage
source_paths:
  - xpz-kb-parallel-setup/SKILL.md
---

# Remote Markdown: Xpz Kb Parallel Setup Skill

Curated traceability card for remote Markdown `xpz-kb-parallel-setup/SKILL.md` from the GeneXus XPZ skills snapshot.

## Agent use

- validar estrutura minima
- liberar ou bloquear proximas acoes
- comparar metadados efetivos
- bloquear triagem ampla se indice estiver defasado
- listar wrappers esperados e presentes
- classificar ausente, orfao ou quebrado

## Guardrails

- nao usar pasta real da KB
- bloquear indice se gate falhar
- nao inferir frescor por data de arquivo
- drift documental local tambem e pendencia de setup
- inventario e diagnostico e nao corrige wrappers sozinho
- nao deletar nem copiar wrappers sem aprovacao

## Traceability

- `xpz-kb-parallel-setup/SKILL.md`
