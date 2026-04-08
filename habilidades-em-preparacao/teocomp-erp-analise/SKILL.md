---
name: externalproject-erp-analise
description: Use when working on the ExternalProject GeneXus KB or XPZ inside the Cursor-GeneXus workspace and you need fast read-only context about objects, frameworks, architecture, menus, permissions, K2BTools, WorkWithPlus, or GAM before answering.
---

# ExternalProject KB Analysis

Stack target: k2b

Use this skill when the task is about understanding, explaining, querying, or safely preparing changes for the ExternalProject GeneXus knowledge base or its exported artifacts inside the `Cursor-GeneXus` workspace.

## Core rule

- Treat `C:\KBs\ExternalProject` as read-only source material.
- Never write into `C:\KBs\ExternalProject`.
- Use the workspace as the only writable area for notes, exports, and reports.

## Primary artifacts

- Portal central:
  - `documentacao/portal-genexus/README.md`
- Portal volumes:
  - `documentacao/portal-genexus/v01-fundamentos/README.md`
  - `documentacao/portal-genexus/v02-atlas-externalproject-erp/README.md`
  - `documentacao/portal-genexus/v03-frameworks-e-padroes/README.md`
  - `documentacao/portal-genexus/v04-operacao-e-diagnostico/README.md`
  - `documentacao/portal-genexus/v05-casos-guiados/README.md`
  - `documentacao/portal-genexus/v06-referencias-e-apendices/README.md`
  - `documentacao/portal-genexus/v08-trilha-k2btools/README.md`
- Dossier:
  - `documentacao/analises/2026-04-07-externalproject-erp-kb-readonly-dossie.md`
- Generated KB report:
  - `documentacao/analises/2026-04-07-externalproject-erp-kb-inspecao.md`
- Generated KB JSON:
  - `artefatos/relatorios/externalproject-erp-kb-inspecao.json`
- Reference map:
  - `documentacao/referencias/genexus-k2b-wwp-gam-fontes.md`
- Playbook:
  - `documentacao/guias/genexus-kb-readonly-playbook.md`
- KB read-only tools:
  - `utilitarios/inspect_genexus_kb.py`
  - `utilitarios/search_nav_objects.py`
- XPZ generator:
  - `utilitarios/analyze_externalproject_erp_xpz.py`
- Workspace outputs:
  - `artefatos/exportacoes/`
  - `artefatos/relatorios/`
  - `artefatos/temporarios/`

## Fast workflow

1. Read the portal first, then the most relevant volume for the request.
2. Check the generated KB report when the request is about KB structure rather than XPZ source.
3. Use `genexus-kb-readonly` for the generic workflow and read-only rule set.
4. Use `genexus-framework-triage` to classify the object or dependency chain.
5. Use `genexus-menu-security` for access, menu, or startup questions.
6. Only re-open source material if the request depends on fresh excerpts or verification.
7. If the user asks to inspect or edit `GenericLoadRoutine`, pair this skill with:
   - `habilidades-em-preparacao/genexus-xpz-dadoscarga/SKILL.md`

## What is already known

- The project mixes `K2BTools`, `WorkWithPlus`, and `GAM`.
- Recent critical areas are concentrated in:
  - `GenericLoadRoutine`
  - `K2BListAllMenusInitializations`
  - `K2BListAllStaticMenus`
  - `K2BFSG.FastStartGAMMenu`
  - `prCargaSistema`
  - `prAPIClienteEmpresaCRUD`
  - `APIAtulizaClienteEmpresas`
- Business center of gravity:
  - `Pedido`
  - `Cliente`
  - `Produto`
  - `Usuario`
  - `Menu`

## How to query the inventory quickly

Examples:

```powershell
python - <<'PY'
import json
from pathlib import Path
data = json.loads(Path('documentacao/analises/2026-04-06-externalproject-erp-xpz-inventario.json').read_text(encoding='utf-8'))
for obj in data['objects']:
    if obj['name'] == 'GenericLoadRoutine':
        print(obj['type_name'], obj['papel_provavel'])
PY
```

```powershell
python - <<'PY'
import json
from pathlib import Path
data = json.loads(Path('documentacao/analises/2026-04-06-externalproject-erp-xpz-inventario.json').read_text(encoding='utf-8'))
for obj in data['objects']:
    if obj['provavel_origem'].startswith('hibrido'):
        print(obj['fully_qualified_name'] or obj['name'], obj['provavel_origem'])
PY
```

## When to inspect the XPZ again

Re-open the XPZ when:

- the user asks for a line/source-level explanation;
- the user wants a patch in a specific object;
- you need to verify whether the inventory is stale relative to a newer XPZ;
- the request targets an object not covered enough by the current dossier excerpts.

Use:

```powershell
python utilitarios/inspect_genexus_kb.py "C:\KBs\ExternalProject"
python utilitarios/search_nav_objects.py "C:\KBs\ExternalProject" --query "WWPedido" --kind wwp --json
python utilitarios/inspect_xpz.py "c:\Users\Win11\Desktop\ExternalProjectErp.xpz"
python utilitarios/edit_xpz.py extract-source "c:\Users\Win11\Desktop\ExternalProjectErp.xpz" GenericLoadRoutine --out ".\artefatos\exportacoes\GenericLoadRoutine.txt"
python utilitarios/analyze_externalproject_erp_xpz.py "c:\Users\Win11\Desktop\ExternalProjectErp.xpz"
```

## Interpretation guidelines

- Treat `Transaction`, `Table`, `SDT`, `Procedure`, and `API` objects as the core business slice unless the dossier proves otherwise.
- Treat `K2BEntityServices`, `Trn Form`, `K2BMenu`, notifications, comments, meetings, and design-system objects as framework slices.
- Treat `WW*`, `ExportWW*`, `ReportWW*`, and `WWPBaseObjects` as the WorkWithPlus slice.
- For permissions or menu requests, inspect `GenericLoadRoutine`, `K2BFSG.FastStartGAMMenu`, `K2BListAllStaticMenus`, and `K2BListAllMenusInitializations` together.
- When an object is classified as custom but has K2B or WWP signals, interpret it as a business object wrapped by patterns, not as a pure framework artifact.
- For authoring guidance, treat this KB as the `k2b` study case even when `WW*` surfaces appear.

## Companion skills

- `habilidades-em-preparacao/genexus-kb-readonly/SKILL.md`
- `habilidades-em-preparacao/genexus-framework-triage/SKILL.md`
- `habilidades-em-preparacao/genexus-menu-security/SKILL.md`
- `habilidades-em-preparacao/externalproject-erp-kb-adapter/SKILL.md`
- `habilidades-em-preparacao/genexus-k2b-authoring/SKILL.md`
