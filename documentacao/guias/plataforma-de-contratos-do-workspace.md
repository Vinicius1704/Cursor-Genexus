# Plataforma de Contratos do Workspace

## Objetivo

Este guia define o contrato editorial e tecnico que governa o workspace `Cursor-GeneXus`.
Ele existe para manter portal, skills, catalogos e corpus coerentes para humanos e agentes, sem depender de texto livre ou convencoes implicitas.

## O que esta sob contrato

- `documentacao/portal-genexus/**/*.md`
- `habilidades-em-preparacao/*/SKILL.md`
- catalogos e matrizes exportados por `utilitarios/`
- saidas publicas geradas por utilitarios, incluindo stdout, JSON e Markdown versionado

## Contrato de privacidade

A anonimização do workspace vale para toda a superficie publica do projeto.

Regras obrigatorias:

- clientes devem aparecer apenas como `ExternalProject` e `ExternalProject`
- documentacao versionada nao deve expor nomes reais, caminhos reais de KB ou identificadores confidenciais
- codigo versionado e fixtures de teste nao devem reintroduzir identidades reais
- stdout e JSON gerado por utilitarios devem publicar apenas aliases e rotulos sanitizados
- qualquer mapeamento para diretorios reais locais deve acontecer so por variavel de ambiente ou configuracao privada de execucao

Regra pratica:

- se um dado so existe para a maquina local funcionar, ele nao deve virar conteudo publicado do workspace

Existe uma lista interna de identificadores reais proibidos na superficie versionada.

Esses identificadores nao devem aparecer nem em conteudo nem em nome de arquivo versionado, e o validador do workspace deve falhar se qualquer um deles reaparecer.

Corolario operacional:

- consolidacoes tecnicas recentes devem transformar detalhes sensiveis em padroes, fluxos e aliases publicos
- estudos de caso podem citar objetos e familias tecnicas, mas nao devem expor tenant, empresa, cookie, credencial, banco, host ou identificador real

## Contrato de leitura: universal versus contextual

Use `documentacao/guias/` e `documentacao/portal-genexus/` como fonte das regras permanentes do workspace.
Use `documentacao/analises/` para evidencias, sessoes datadas e estudos de caso.

Regra pratica:

- se uma regra so apareceu em um dossie ou caso guiado, trate como aprendizado contextual
- se ela tambem foi promovida para guia ou trilha, trate como contrato universal

## Contrato de exportacao incremental

Quando a saida publica do trabalho envolver `XPZ`, o contrato operacional padrao do workspace e:

- exportar apenas o delta necessario
- incluir todo objeto novo
- incluir todo objeto alterado
- excluir `Knowledge Base`, `Version` e `Environment Properties` quando nao fizerem parte funcional da mudanca

Regra pratica:

- se o pacote leva configuracao de ambiente sem necessidade funcional, ele esta grande demais e ruidoso demais

## Contrato de higiene operacional

Regras operacionais consolidadas nesta fase:

- o workspace deve manter um branch principal canonico
- branch auxiliar de tarefa deve ser removido depois da integracao
- arquivos temporarios de execucao nao devem permanecer no worktree ao fim da rodada

## Contrato das skills

Toda `SKILL.md` deve ter front matter YAML com:

- `id`
- `titulo`
- `stack_profile`
- `skill_type`
- `kb_scope`
- `frameworks`
- `fontes_principais`
- `relacionados`
- `maturidade`
- `tags`

Campos legados como `name` e `description` podem permanecer por compatibilidade, mas nao substituem o contrato acima.

Enums controlados:

- `stack_profile`: `generic`, `k2b`, `wwp`
- `skill_type`: `triage`, `analysis`, `adapter`, `authoring`, `validation`, `orchestration`
- `kb_scope`: `generic`, `external-project`, `externalproject`, `xpz`
- `frameworks`: `genexus`, `gam`, `k2btools`, `workwithplus`
- `maturidade`: `seed`, `operational`, `audited`

Secoes obrigatorias no corpo:

- `## Purpose`
- `## When to use`
- `## Primary references`
- `## Workflow`
- `## Guardrails`
- `## Outputs`
- `## Handoff`

## Contrato do portal

Toda pagina do portal deve declarar:

- `id`
- `titulo`
- `tipo`
- `stack_profile`
- `frameworks`
- `confianca_maxima`
- `fontes_principais`
- `relacionados`
- `tags`

Vocabulario controlado:

- `tipo`: `portal`, `volume`, `capitulo`, `apendice`
- `confianca_maxima`: `confirmado`, `sinal forte`, `sinal fraco`, `desconhecido`

Regra de coerencia por volume:

- `v01` ate `v07`: `generic`
- `v08`: `k2b`
- `v09`: `wwp`

## Como criar uma nova skill

1. Escolha o `stack_profile`, `skill_type` e `kb_scope` antes de escrever o corpo.
2. Preencha todo o front matter com referencias locais resolviveis e rotulos publicos sanitizados.
3. Escreva as sete secoes obrigatorias.
4. Defina `relacionados` com as skills e docs que participam do handoff.
5. Rode `python utilitarios/validar_contratos_workspace.py --json`.
6. Atualize o catalogo e, se fizer sentido, regenere o corpus.

## Como migrar uma skill legada

1. Mova metadata implicita do corpo para o front matter.
2. Converta regras livres em `Purpose`, `Workflow`, `Guardrails`, `Outputs` e `Handoff`.
3. Troque dependencias textuais como `Stack target:` por `stack_profile` no YAML.
4. Adicione referencias locais em `fontes_principais` e dependencias em `relacionados`.
5. Rode o validador e revise o catalogo exportado.

## Como promover maturidade

- `seed`: skill com contrato minimo valido e objetivo claro
- `operational`: skill com referencias, workflow e handoff prontos para uso recorrente
- `audited`: skill validada estruturalmente e usada pelos exportadores sem excecao ou tratamento especial

Promover maturidade exige:

- contrato valido
- referencias resolvidas
- handoff coerente
- uso sem excecoes nos exportadores e testes

## Como decidir entre skill, portal e utilitario

Use `skill` quando:

- a resposta exige um fluxo operacional curto
- ha decisao de roteamento, guardrail ou handoff entre trilhas

Use `portal` quando:

- o objetivo principal e explicar, documentar ou consolidar conhecimento
- a leitura humana precisa ser a porta de entrada

Use `utilitario` quando:

- ha uma operacao reproduzivel que deve gerar evidencia objetiva
- a resposta depende de saida estruturada, inspecao ou exportacao automatica

Regra pratica:

- se precisa orientar comportamento, escreva ou ajuste uma skill
- se precisa ensinar contexto, escreva ou ajuste o portal
- se precisa provar algo com saida reproduzivel, crie ou ajuste um utilitario

## CLIs oficiais do contrato

Validacao estrutural:

```powershell
python utilitarios/validar_contratos_workspace.py --json
```

### Links no corpo dos documentos

O validador tambem verifica links inline (`[texto](caminho)`) e de referencia (`[texto]: caminho`) no corpo dos documentos Markdown:

- caminhos absolutos locais (como `C:\...` ou `/caminho/...`) sao rejeitados; use caminhos relativos
- caminhos relativos sao resolvidos contra o diretorio do documento e verificados contra o filesystem
- URLs HTTP/HTTPS e links de fragmento (`#secao`) sao ignorados

Essa regra se aplica a todos os documentos do portal e skills validados por `validar_contratos_workspace.py`.

Catalogo normalizado:

```powershell
python utilitarios/exportar_catalogo_workspace.py --stack all --json
```

Snapshot humano versionado:

```powershell
python utilitarios/exportar_catalogo_workspace.py --stack all --out documentacao/analises/2026-04-08-catalogo-workspace-contratual.md
```

Artefato JSON local regeneravel:

```powershell
python utilitarios/exportar_catalogo_workspace.py --stack all --json --out artefatos/relatorios/catalogo-workspace-contratual.json
```
