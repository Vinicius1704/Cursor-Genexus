# Cursor-Genexus

GeneXus assistido por IA, com curadoria segura de conhecimento, contratos, validadores, templates e automacoes locais.

Este e o repositorio Git atual do projeto:

- GitHub: `https://github.com/Vinicius1704/Cursor-Genexus`
- Branch default: `main`
- Branch operacional unica: `main`
- Projeto interno: `Cursor-GeneXus/`

O codigo, os testes, as skills, os templates e a documentacao tecnica vivem dentro de `Cursor-GeneXus/`. Esta raiz externa existe para orientar quem clona o repositorio e precisa chegar rapidamente ao workspace real.

## Estado Atual

O projeto foi migrado para `Vinicius1704/Cursor-Genexus` com `main` como branch default. A validacao tecnica feita antes desta revisao documental confirmou:

- `python utilities/workspace_contracts.py`: `Errors: 0`
- `python utilities/genexus_knowledge.py validate --json`: `error_count: 0`
- `python -m unittest discover -s tests`: `143` testes OK
- Knowledge Layer: `143` cards e `105` Markdown remotos cobertos
- XPZ scripts: `132` scripts remotos de topo e `6` scripts de manutencao
- Snapshot curado: `b00e213f09710cdd2ad5799adc95b3b4a0fb82b6`
- KB Intelligence local: `schema_version = 2`
- Runtime PowerShell esperado para templates: `pwsh` 7.4+

O workspace e seguro por desenho: nao versiona XPZ bruto, SQLite derivado, inventario real de KB, logs reais, credenciais, GUIDs de terceiros ou JSON empirico de acervos externos.

## Como Entrar

```powershell
cd Cursor-GeneXus
python utilities/workspace_contracts.py
python utilities/genexus_knowledge.py validate --json
python -m unittest discover -s tests
```

Para tarefas GeneXus ou XPZ, comece pelo preflight:

```powershell
python utilities/genexus_knowledge.py preflight --task "descreva a tarefa" --json
```

O preflight aponta cards, skills, guardrails, riscos e comandos recomendados. Ele nao substitui GeneXus real, importacao, specify, generate, build, reorg ou validacao humana.

## Mapa De Leitura

- [README interno](Cursor-GeneXus/README.md): visao completa do workspace operacional
- [AGENTS](Cursor-GeneXus/AGENTS.md): guia para agentes AI que trabalham no projeto
- [Documentacao](Cursor-GeneXus/documentation/README.md): portal humano, guias, referencias e analises
- [Estado operacional atual](Cursor-GeneXus/documentation/guides/estado-operacional-atual-do-projeto.md): status, comandos, gates e limites
- [Repositorio e publicacao](Cursor-GeneXus/documentation/guides/repositorio-e-publicacao.md): contrato de `origin`, `main`, validacao e push
- [Trilha XPZ](Cursor-GeneXus/documentation/genexus-portal/v10-xpz-platform-track/README.md): plataforma XPZ local curada
- [KB Intelligence Local](Cursor-GeneXus/documentation/guides/kb-intelligence-local-playbook.md): contrato do indice SQLite derivado
- [Templates](Cursor-GeneXus/templates/README.md): XML e PowerShell sanitizados

## Politica De Branch

`main` deve permanecer a branch default do repositorio. Mudancas ordinarias devem ser integradas em `main` depois de validacao local. Branches antigas ou experimentais nao devem ser mantidas como superficie operacional permanente, salvo pedido explicito.

Antes de publicar:

```powershell
cd Cursor-GeneXus
python utilities/workspace_contracts.py
python utilities/genexus_knowledge.py validate --json
python -m unittest discover -s tests
git diff --check
git status -sb
```

Depois disso, publique a partir da raiz Git:

```powershell
git push origin main
```

## Fronteiras

Este repositorio entrega conhecimento curado e ferramentas locais para trabalhar com GeneXus. Ele nao promete sucesso de importacao, compilacao, reorg, runtime ou operacao real sem ambiente GeneXus, KB real, backup, logs e aprovacao explicita.
