{
  "stack_profile": "all",
  "record_count": 69,
  "records": [
    {
      "id": "portal-genexus-readonly",
      "titulo": "Portal Enciclopedico Read-Only para GeneXus, GAM, K2BTools e WorkWithPlus",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "portal",
        "kb-readonly",
        "external-project"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Portal Enciclopedico Read-Only\n\n## Leitura executiva\n\nEste portal organiza o estudo do KB `ExternalProject` em modo somente leitura e separa o conteudo em volumes tematicos para servir tanto a humanos quanto a agentes.\nEle nao substitui os artefatos originais; ele cria uma camada de navegacao, decisao e referencia sobre o que ja foi medido, analisado e confirmado.\n\n`ExternalProject` e `ExternalProject` sao os unicos identificadores publicos aceitos para os clientes estudados neste workspace. Os utilitarios locais que recebem `<kb_dir>` ou `--kb-dir` aceitam esses aliases diretamente e podem resolve-los por variavel de ambiente; a resolucao para diretorios reais locais deve permanecer privada e nunca aparecer em documentacao, stdout ou JSON publicado.\n\nO foco aqui e operacional: decidir o que olhar, em que ordem, com qual ferramenta, e quando confiar em um sinal local, em uma fonte oficial ou em um caso da comunidade.\nNa plataforma atual, o `KB` entra como fonte de leitura, catalogacao e suporte ao raciocinio. A superficie canonica para artefatos editaveis, criacao, mutacao e validacao continua sendo `XPZ`.\nNesta fase forte, o `KB` tambem pode ser projetado como `evidence_pack`, com candidatos a alvo, compatibilidade, limites explicitos e contexto de navegacao para preparar o trabalho em `XPZ`.\n\nLeituras de auditoria e manutencao do proprio workspace ficam em `documentacao/analises/`, com destaque para `2026-04-08-auditoria-completa-do-repositorio.md`.\nO contrato editorial e tecnico que agora governa skills, portal e catalogos fica em `documentacao/guias/plataforma-de-contratos-do-workspace.md`.\nA nova camada universal de snapshot, catalogacao, planejamento, mutacao `XPZ-first` e validacao foi resumida em `documentacao/analises/2026-04-08-plataforma-universal-kb-xpz.md`.\n\n## Regras do portal\n\n- `C:\\KBs\\ExternalProject` continua intocavel para escrita.\n- `C:\\KBs\\ExternalProject` continua intocavel para escrita.\n- Todo o material novo vive no workspace atual.\n- Cada pagina deve separar fato, inferencia e limite.\n- A classificacao deve usar `confirmado`, `sinal forte`, `sinal fraco` ou `desconhecido`.\n- As fontes externas ficam sempre separadas em `oficial`, `pratica validada` e `comunidade`.\n- Toda orientacao de autoria deve declarar a trilha: `generic`, `k2b` ou `wwp`.\n- `K2BTools` e `WorkWithPlus` nao devem ser misturados na mesma receita, laboratorio ou validacao.\n- Toda skill em `habilidades-em-preparacao/` deve usar front matter contratual e secoes obrigatorias.\n- O workspace deve permanecer validavel por `python utilitarios/validar_contratos_workspace.py --json`.\n- Toda saida publica derivada do workspace deve preservar a anonimizacao com `ExternalProject` e `ExternalProject`.\n\n## Mapa de leitura\n\n1. Comece pelos fundamentos e pela disciplina de evidencias.\n2. Passe pelo atlas do ExternalProject para entender o que esta na KB real.\n3. Leia os volumes de framework para reconhecer padroes gerados e convencoes.\n4. Use o v07 quando a pergunta for \"como criar\" e ainda nao houver stack definido.\n5. Entre no v08 para a trilha `k2b` e no v09 para a trilha `wwp`.\n6. Use a metade operacional quando precisar decidir, diagnosticar ou orientar uma acao.\n7. Feche nos apendices quando precisar de fontes, glossario ou atalho de consulta.\n\n## Rotas rapidas por tarefa\n\n- Quero escolher a trilha certa: [v07 - Fundamentos de autoria](v07-fundamentos-de-autoria/README.md)\n- Quero criar com K2BTools: [v08 - Trilha K2BTools](v08-trilha-k2btools/README.md)\n- Quero criar com WorkWithPlus: [v09 - Trilha WorkWithPlus](v09-trilha-workwithplus/README.md)\n- Quero validar se um objeto e `k2b`, `wwp` ou `generic`: [v03 - Frameworks e padroes](v03-frameworks-e-padroes/README.md)\n- Quero decidir entre KB, XPZ e docs oficiais: [v05 - Casos guiados](v05-casos-guiados/README.md)\n\n## Volumes existentes e novos\n\n| Volume | Status | Foco | Entrada principal |\n| --- | --- | --- | --- |\n| v01 - Fundamentos | existente | metodo de leitura read-only | [Playbook de leitura](../guias/genexus-kb-readonly-playbook.md) |\n| v02 - Atlas ExternalProject | existente | dossie e inspecao da KB | [Dossie](../analises/2026-04-07-external-project-kb-readonly-dossie.md) |\n| v03 - Frameworks e padroes | existente | fontes e heuristicas base | [Catalogo de fontes](../referencias/genexus-k2b-wwp-gam-fontes.md) |\n| v04 - Operacao e diagnostico | novo | matrizes e leitura operacional | [README do volume](v04-operacao-e-diagnostico/README.md) |\n| v05 - Casos guiados | novo | cenarios prontos de decisao | [README do volume](v05-casos-guiados/README.md) |\n| v06 - Referencias e apendices | novo | catalogo de fontes e atalho de consulta | [README do volume](v06-referencias-e-apendices/README.md) |\n| v07 - Fundamentos de autoria | novo | base neutra de criacao e selecao de stack | [README do volume](v07-fundamentos-de-autoria/README.md) |\n| v08 - Trilha K2BTools | novo | autoria e validacao em `ExternalProject` + K2B | [README do volume](v08-trilha-k2btools/README.md) |\n| v09 - Trilha WorkWithPlus | novo | autoria e validacao em `ExternalProject` + WWP | [README do volume](v09-trilha-workwithplus/README.md) |\n\n## Como este portal conversa com o restante do workspace\n\n- Os dossies em `documentacao/analises/` sao o registro factual.\n- Os guias em `documentacao/guias/` sao o metodo de trabalho.\n- As referencias em `documentacao/referencias/` sao a ponte para fontes externas.\n- O manifest canonico do corpus oficial fica em `documentacao/referencias/corpus-docs-oficiais-manifest.json`.\n- Os utilitarios em `utilitarios/` produzem evidencias reproduziveis.\n- `snapshot_genexus_input.py`, `catalogar_objetos_genexus.py`, `planejar_mudanca_genexus.py`, `aplicar_mudanca_xpz.py`, `validar_mudanca_genexus.py`, `comparar_snapshots_genexus.py`, `ingestar_docs_oficiais.py` e `buscar_docs_oficiais.py` formam a base da nova plataforma universal `KB/XPZ`.\n- o planner da plataforma universal agora aceita `intent.json` e tambem pedido em linguagem natural, com bloqueio explicito de ambiguidade e justificativas rastreaveis\n- a aplicacao `XPZ-first` agora devolve bundle completo com `output.xpz`, `rollback.xpz`, `bundle-manifest.json`, `diff.json`, `validation-report.json` e `certification-report.json`\n- a saida editavel do fluxo `XPZ-first` deve permanecer dentro do workspace, preferencialmente em `artefatos/exportacoes/`, e o CLI agora bloqueia colisao entre `input`, `out` e `rollback`\n- o diff da plataforma deixou de ser apenas estrutural e passou a expor delta semantico por familia e por papel de framework\n- o corpus oficial local agora inclui `knowledge_packs`, filtros por `compatibility` e `framework_role` e validacao cruzada entre manifest canonico e projecoes humanas\n- As skills em `habilidades-em-preparacao/` continuam como a camada de uso operacional, mesmo que o portal seja a porta de entrada humana.\n- `utilitarios/validar_contratos_workspace.py` valida portal, skills e relacoes cruzadas.\n- `utilitarios/exportar_catalogo_workspace.py` gera o catalogo normalizado para humanos e agentes.\n- `artefatos/relatorios/` guarda saidas locais regeneraveis; apenas um subconjunto muito pequeno e versionado no Git.\n- Mesmo quando uma saida local for versionada, ela deve permanecer sanitizada com os aliases publicos.\n\n## Uso pratico\n\n- Para entender o projeto rapido, leia primeiro o v04 e o v05.\n- Para justificar uma conclusao, volte ao v02 e ao v06.\n- Para explicar um comportamento de framework, ancore a resposta em v03 e nas fontes oficiais.\n- Para orientar criacao de objetos, comece sempre em v07 e so depois escolha v08 ou v09.\n- Para evoluir o proprio workspace com seguranca, leia `documentacao/guias/plataforma-de-contratos-do-workspace.md`.",
      "relacionados": [
        "v01-fundamentos/README.md",
        "v02-atlas-external-project/README.md",
        "v03-frameworks-e-padroes/README.md",
        "v04-operacao-e-diagnostico/README.md",
        "v05-casos-guiados/README.md",
        "v06-referencias-e-apendices/README.md",
        "v07-fundamentos-de-autoria/README.md",
        "v08-trilha-k2btools/README.md",
        "v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../guias/genexus-kb-readonly-playbook.md",
        "../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../analises/2026-04-07-external-project-kb-inspecao.md",
        "../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "portal",
      "caminho": "documentacao/portal-genexus/README.md"
    },
    {
      "id": "v01-modelo-de-evidencia",
      "titulo": "Modelo de evidencia para estudo read-only da KB",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "evidencia",
        "confianca",
        "confirmado",
        "sinal-forte"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Modelo de evidencia\n\n## Leitura executiva\n\nO portal separa o que foi visto na KB do que foi inferido a partir de padroes GeneXus, K2BTools e WorkWithPlus. Isso evita a armadilha comum de transformar um sinal forte em certeza operacional.\n\nO criterio central e: se a fonte local confirma, o texto chama de `confirmado`; se a fonte local sugere e a documentacao externa reforca, o texto chama de `sinal forte`; se o sinal existe mas ainda e fraco, o texto nao fecha conclusao.\n\n## Fatos observaveis\n\n- `model.ini` revela configuracao da KB, recursos e varias preferencias do ambiente.\n- `nav_objs.xml` mostra nomes de navegacao e a superficie mais acessivel para triagem rapida.\n- `iar_objs.xml` ajuda a cruzar a leitura quando a navegacao nao basta.\n- `knowledgebase.connection` confirma como a KB se conecta ao ambiente e ao data store.\n- `UserControls` e `CSSLibraries` indicam extensoes e suporte visual.\n\n## Regras de classificacao\n\n| Nivel | Quando usar | Exemplo |\n| --- | --- | --- |\n| `confirmado` | A fonte local mostra de forma direta | `K2BToolsStatus=Active` |\n| `sinal forte` | A fonte local sugere e a documentacao externa reforca | layout Aries com menu vertical |\n| `sinal fraco` | Ha indicio, mas ainda falta cruzamento | um objeto com nome de framework dentro de um caminho ambiguo |\n| `desconhecido` | Nao ha base suficiente | ausencia de index ou arquivo base |\n\n## Leituras erradas que este volume evita\n\n- Concluir regra de negocio pelo nome do objeto.\n- Concluir uso em producao apenas porque existe um artefato gerado.\n- Misturar observacao local com recomendacao oficial sem separar origem.\n- Assumir que um objeto de framework pode ser editado livremente.\n\n## Uso pratico\n\nSempre escreva a conclusao final em duas camadas:\n\n1. O que foi confirmado.\n2. O que e interpretacao com nivel de confianca.\n\nEsse simples corte melhora a confiabilidade do portal inteiro.",
      "relacionados": [
        "README.md",
        "02-leitura-dos-arquivos-base.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../guias/genexus-kb-readonly-playbook.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v01-fundamentos/01-modelo-de-evidencia.md"
    },
    {
      "id": "v01-leitura-arquivos-base",
      "titulo": "Leitura dos arquivos-base da KB",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "model.ini",
        "nav_objs",
        "iar_objs",
        "knowledgebase.connection"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Leitura dos arquivos-base\n\n## Leitura executiva\n\nO portal prioriza um pequeno conjunto de arquivos que normalmente dizem mais sobre a KB do que a superficie visual do workspace. Para o `ExternalProject`, a leitura ja mostrou GeneXus 18.0.187794 U14, `Theme=AriesCustom`, `K2BToolsStatus=Active`, data store `GAM` e `UserControls=data001`.\n\nEsses sinais nao dizem tudo sobre o negocio, mas dizem bastante sobre a engenharia da KB e sobre como interpretar o resto do material.\n\n## Arquivos canonicos\n\n### `model.ini`\n\n- Preferencias da KB\n- Status de `K2BTools`\n- Tema e master page\n- Sinais de seguranca integrada\n- Recursos e versoes de pacotes\n\n### `knowledgebase.connection`\n\n- Nome do banco\n- Instancia de servidor\n- Integracao de seguranca\n- Caminho do ambiente\n\n### `.gxw`\n\n- Versao do GeneXus\n- Nome amigavel do produto\n- Versao do snapshot\n\n### `nav_objs.xml`\n\n- Nomes de objetos\n- Caminhos de navegacao\n- Familia provavel de cada objeto\n\n### `iar_objs.xml`\n\n- Complemento para leitura de objetos e tabelas\n- Ajuda a entender relacionamento entre entidades e navegacao\n\n### `UserControls` e `CSSLibraries`\n\n- Indicam extensoes de interface\n- Ajudam a mapear a camada visual sem abrir objetos um por um\n\n## Sinais praticos no ExternalProject\n\n- `K2BListAllMenusInitializations` e `K2BListAllStaticMenus` mostram que o menu possui camada de geracao central.\n- `K2BFSG.FastStartGAMMenuLoader` reforca a intersecao entre menu, seguranca e K2B.\n- `WWPedido`, `ExportWWPedido` e `ReportWWPedido` confirmam a convivencia com WorkWithPlus.\n- `K2BTools.Comments.*` e `K2BTools.Notifications.*` indicam areas de colaboracao e notificacao da suite.\n\n## Uso pratico\n\nAo abrir uma KB desconhecida, leia nessa ordem:\n\n1. `model.ini`\n2. `.gxw`\n3. `nav_objs.xml`\n4. `iar_objs.xml`\n5. `knowledgebase.connection`\n6. `UserControls` e `CSSLibraries`\n\nSe algum desses itens faltar, registre a lacuna antes de continuar.",
      "relacionados": [
        "README.md",
        "01-modelo-de-evidencia.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../guias/genexus-kb-readonly-playbook.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v01-fundamentos/02-leitura-dos-arquivos-base.md"
    },
    {
      "id": "v01-fundamentos-readonly",
      "titulo": "Fundamentos de leitura read-only da KB GeneXus",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "kb-readonly",
        "evidencia",
        "metodologia",
        "genexus"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Fundamentos\n\n## Leitura executiva\n\nEste volume define a disciplina de leitura da KB sem escrita, para que o restante do portal se apoie em evidencias e nao em impressao visual ou memoria operacional. A regra e simples: primeiro confirmar o que a KB diz, depois separar o que e inferencia, e so entao cruzar com a documentacao externa.\n\nO foco aqui nao e o negocio, e sim o metodo. Se o metodo falha, o atlas do projeto e os capitulos de frameworks tambem ficam inseguros.\n\n## Capitulos\n\n- [Modelo de evidencia](01-modelo-de-evidencia.md)\n- [Leitura dos arquivos-base](02-leitura-dos-arquivos-base.md)\n\n## O que este volume garante\n\n- O KB fonte continua intocavel.\n- Os fatos locais sao documentados como fatos, nao como conclusoes.\n- As inferencias sempre carregam um nivel de confianca.\n- Os capitulos seguintes usam a mesma linguagem de classificacao.\n\n## Relacao com o restante do portal\n\nEste volume alimenta o atlas do ExternalProject e os capitulos de frameworks. Quando houver duvida entre \"o que a KB mostra\" e \"o que a ferramenta costuma gerar\", o leitor deve voltar para os fundamentos antes de tirar conclusao.\n\n## Uso pratico\n\n- Use este volume antes de qualquer conclusao sobre ownership, menu, permissao ou customizacao.\n- Se a resposta depender de decisao operacional, avance para o v04 depois de fechar o metodo.",
      "relacionados": [
        "../README.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../guias/genexus-kb-readonly-playbook.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v01-fundamentos/README.md"
    },
    {
      "id": "v02-perfil-geral-external-project",
      "titulo": "Perfil geral do ExternalProject",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "perfil",
        "external-project",
        "k2btools",
        "wwp"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Perfil geral\n\n## Leitura executiva\n\nO `ExternalProject` aparenta ser uma KB de ERP com forte uso de `K2BTools`, convivendo com `WorkWithPlus` e `GAM`. A leitura da configuracao local mostra nao apenas a presenca dessas tecnologias, mas tambem a forma como elas se cruzam no nivel de menu, navegacao e seguranca.\n\nO fato mais importante para o portal e que essa KB nao deve ser lida como \"GeneXus puro\". Ela e uma KB baseada em GeneXus, mas mediada por camadas de framework que organizam a geracao e a experiencia de uso.\n\n## Fatos observaveis\n\n- `GeneXus 18.0.187794 U14`.\n- `Theme=AriesCustom`.\n- `IntegratedSecurityLevel=SecurityHigh`.\n- `PWFEnableGamRolesSynchronization=Yes`.\n- `K2BToolsStatus=Active` em varias seccoes do `model.ini`.\n- Data store `GAM` presente.\n- `UserControls` contem `data001`.\n- `nav_objs.xml` possui varias entradas de `K2B*`, `WW*`, `ExportWW*`, `ReportWW*` e `GAM*`.\n\n## Interpretacao segura\n\n- `K2BTools` parece ser a camada organizadora principal.\n- `WorkWithPlus` aparece na superficie de navegacao e nos relatorios/exportacoes.\n- `GAM` funciona como eixo de identidade e permissao.\n- O projeto mistura objetos gerados, objetos de suporte e areas customizadas de negocio.\n\n## Uso pratico\n\nUse este perfil como pagina de entrada para responder perguntas do tipo:\n\n- \"Que tipo de KB e esta?\"\n- \"Que frameworks dominam?\"\n- \"Onde provavelmente esta o menu?\"\n- \"Onde esta a linha entre padrao e customizacao?\"",
      "relacionados": [
        "README.md",
        "02-menu-seguranca-gam.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../analises/2026-04-06-external-project-xpz-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v02-atlas-external-project/01-perfil-geral.md"
    },
    {
      "id": "v02-menu-seguranca-gam",
      "titulo": "Menu, seguranca e GAM no ExternalProject",
      "stack_profile": "generic",
      "frameworks": [
        "gam",
        "k2btools",
        "genexus"
      ],
      "tags": [
        "menu",
        "permissao",
        "gam",
        "seguranca"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Menu, seguranca e GAM\n\n## Leitura executiva\n\nA KB mostra uma estrutura onde menu, permissao e identidade nao estao isolados. O fluxo observado envolve `K2BListAllMenusInitializations`, `K2BListAllStaticMenus`, `K2BGetUserMenu`, `K2BFSG.FastStartGAMMenuLoader` e procedimentos customizados de permissao.\n\nO portal trata esse conjunto como uma mesma zona de leitura, porque em KBs com K2B e GAM o menu costuma ser a porta de entrada da permissao real.\n\n## Fatos observaveis\n\n- `IntegratedSecurityLevel=SecurityHigh`.\n- `PWFEnableGamRolesSynchronization=Yes`.\n- `GAM` aparece como data store.\n- `model.ini` aponta recursos `K2BEntityServices` e `K2BMenu`.\n- `nav_objs.xml` inclui `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu`.\n- `nav_objs.xml` inclui `prGetPermissoesGrupoByMenu`, `prCRUDGAMMenu` e `prSubstituiMenuPrincipal`.\n\n## Leitura cruzada\n\nFontes externas que ajudam a ler esse bloco:\n\n- GeneXus GAM repository/app management: `https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=`\n- K2BTools GAM menu integration: `https://wiki.k2btools.com/k2btools/wiki?21267,Creating+application+menus+using+the+GAM+integration+module=`\n- K2BTools menu display: `https://wiki.k2btools.com/k2btools/wiki?20750,How+to+show+the+menu+in+your+application=`\n\nEssas referencias reforcam que menu pode ser carregado por K2B, espelhado para GAM e apresentado no master page sem ser apenas uma lista visual.\n\n## Uso pratico\n\nQuando a duvida for \"quem controla acesso aqui?\", este e o primeiro lugar a consultar. O centro de leitura e a combinacao:\n\n1. `model.ini`\n2. `nav_objs.xml`\n3. `K2B*` de menu\n4. objetos `GAM*`\n5. procedures customizadas de permissao",
      "relacionados": [
        "README.md",
        "01-perfil-geral.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v02-atlas-external-project/02-menu-seguranca-gam.md"
    },
    {
      "id": "v02-hotspots-familias",
      "titulo": "Hotspots e familias funcionais do ExternalProject",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "hotspots",
        "wwp",
        "k2b",
        "negocio"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Hotspots e familias funcionais\n\n## Leitura executiva\n\nO ExternalProject tem um grupo pequeno de objetos que aparecem repetidamente como pontos de concentracao. Eles combinam negocio, menu, seguranca e fluxo de trabalho. Para estudar a KB sem se perder, o portal trata essas areas como hotspots.\n\n## Hotspots confirmados\n\n### Menu e seguranca\n\n- `K2BListAllMenusInitializations`\n- `K2BListAllStaticMenus`\n- `K2BGetUserMenu`\n- `K2BFSG.FastStartGAMMenuLoader`\n- `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu`\n\n### Navegacao WorkWithPlus\n\n- `WWPedido`\n- `ExportWWPedido`\n- `ReportWWPedido`\n- `WWMenu`\n- `WWMenuSubmenu`\n\n### Colaboracao e notificacoes K2B\n\n- `K2BTools.Comments.*`\n- `K2BTools.Notifications.*`\n- `K2BTools.Meetings.*`\n\n### Negocio e carga\n\n- `GenericLoadRoutine`\n- `prCargaSistema`\n- `APIAtulizaClienteEmpresas`\n- `prAPIClienteEmpresaCRUD`\n\n## Uso pratico\n\n- Se a pergunta for sobre acesso, comece pelo bloco de menu e seguranca.\n- Se a pergunta for sobre listagens e telas de consulta, comece pelo bloco WorkWithPlus.\n- Se a pergunta for sobre integracao ou carga, comece pelo bloco de negocio e carga.\n- Se a pergunta for sobre recursos de framework, pesquise o objeto por familia antes de abrir conclusao tecnica.",
      "relacionados": [
        "README.md",
        "01-perfil-geral.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-06-external-project-xpz-dossie.md",
        "../../analises/2026-04-06-external-project-xpz-inventario.json"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v02-atlas-external-project/03-hotspots-e-familias.md"
    },
    {
      "id": "v02-atlas-external-project",
      "titulo": "Atlas do ExternalProject em modo read-only",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "external-project",
        "atlas",
        "hotspots",
        "menu",
        "permissao"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Atlas do ExternalProject\n\n## Leitura executiva\n\nEste volume descreve a KB real como um sistema composto por nucleo de negocio, camada de menu e seguranca, e varias extensoes de framework. O atlas nao tenta explicar tudo de uma vez; ele aponta onde estao as areas densas e por que elas importam.\n\nOs fatos locais mais fortes mostram uma KB com `K2BTools` ativo, `GAM` presente como data store e uma base visual `AriesCustom`, com navegacao vertical e menu estruturado.\n\n## Capitulos\n\n- [Perfil geral do projeto](01-perfil-geral.md)\n- [Menu, seguranca e GAM](02-menu-seguranca-gam.md)\n- [Hotspots e familias funcionais](03-hotspots-e-familias.md)\n\n## Leitura do atlas\n\nLeitura sugerida:\n\n1. Comece pelo perfil geral.\n2. Depois entenda a costura entre menu, permissao e identidade.\n3. Por fim, olhe os hotspots para localizar rapidamente o que tende a ser consultado com mais frequencia.\n\n## O que o atlas resolve\n\n- Evita espalhar o estudo da KB em milhares de nomes soltos.\n- Mostra quais familias de objeto dominam a superficie de navegacao.\n- Ajuda a decidir se uma questao pertence ao negocio, ao framework ou a um ponto de integracao.\n\n## Uso pratico\n\n- Use este volume para localizar rapidamente hotspots, familias de objeto e areas de maior densidade.\n- Quando a duvida virar classificacao de framework, siga para o v03.",
      "relacionados": [
        "../README.md",
        "../v01-fundamentos/README.md",
        "../v03-frameworks-e-padroes/README.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../analises/2026-04-06-external-project-xpz-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v02-atlas-external-project/README.md"
    },
    {
      "id": "v03-genexus-gam",
      "titulo": "GeneXus e GAM como base de leitura do portal",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam"
      ],
      "tags": [
        "genexus",
        "gam",
        "kb"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# GeneXus e GAM\n\n## Leitura executiva\n\nGeneXus e a camada base da KB, mas o ExternalProject mostra que GAM nao e detalhe acessorio: ele participa da definicao de seguranca, identidade e aplicacao. Por isso o portal trata GeneXus e GAM juntos quando o tema e leitura da plataforma.\n\n## Leitura cruzada com fontes oficiais\n\n- KB preferences: `https://wiki.genexus.com/commwiki/wiki?6775,Tools+-+Options+-+Knowledge+Base=`\n- GAM repositories and applications: `https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=`\n\n## Fatos observaveis na KB\n\n- `IntegratedSecurityLevel=SecurityHigh`.\n- `PWFEnableGamRolesSynchronization=Yes`.\n- `GAM` como data store.\n- `ApiFiles` com artefatos de GAM.\n\n## Uso pratico\n\nSe o pedido e sobre autenticacao, autorizacao, aplicacao ou repositorio, este capitulo e a base. Se o pedido for sobre objeto de tela ou menu, siga para K2BTools e WorkWithPlus.",
      "relacionados": [
        "README.md",
        "04-gerado-vs-customizado.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v03-frameworks-e-padroes/01-genexus-e-gam.md"
    },
    {
      "id": "v03-k2btools-aries",
      "titulo": "K2BTools e Aries no ExternalProject",
      "stack_profile": "generic",
      "frameworks": [
        "k2btools"
      ],
      "tags": [
        "k2btools",
        "aries",
        "menumodel",
        "entity-services"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# K2BTools e Aries\n\n## Leitura executiva\n\nO ExternalProject usa K2BTools como uma camada estrutural forte. O tema Aries, o menu vertical e os recursos de Entity Services e K2BMenu mostram que grande parte da experiencia visual e de navegacao nasce do framework, nao do projeto puro.\n\n## Leitura cruzada com fontes oficiais\n\n- Entity Services: `https://wiki.k2btools.com/k2btools/wiki?22151,Creating+an+Entity+Services+instance`\n- Aries samples: `https://wiki.k2btools.com/k2btools/wiki?22496,Aries+sample+applications`\n- Services builder: `https://wiki.k2btools.com/k2btools/servlet/wiki?22802,Services+builder+basic+concepts=`\n\n## Fatos observaveis na KB\n\n- `K2BToolsStatus=Active`.\n- `Resources:K2BEntityServices==10.3`.\n- `Resources:K2BMenu=K2BMenuBasicObjects=16.0`.\n- `selectedThemeName=K2BTools.DesignSystems.Aries.Aries`.\n- `selectedMasterPageName=K2BTools.DesignSystems.Aries.MasterPage1_VerticalMenu`.\n- `K2BTools_Module_*` e `K2BTools_Theme_*` em `model.ini`.\n\n## Uso pratico\n\nLeia este capitulo quando a pergunta for sobre:\n\n- menu gerado ou atualizado por padrao\n- design system e master page\n- Entity Services e objetos gerados\n- notificacoes, comentarios e outros blocos K2B",
      "relacionados": [
        "README.md",
        "04-gerado-vs-customizado.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v03-frameworks-e-padroes/02-k2btools-e-aries.md"
    },
    {
      "id": "v03-workwithplus",
      "titulo": "WorkWithPlus no ExternalProject",
      "stack_profile": "generic",
      "frameworks": [
        "workwithplus"
      ],
      "tags": [
        "workwithplus",
        "wwp",
        "prompt",
        "security"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# WorkWithPlus\n\n## Leitura executiva\n\nWorkWithPlus aparece no ExternalProject principalmente como camada de navegacao, listagens, relatorios e padroes de experiencia. O portal o trata como complemento de produtividade e apresentacao, nao como substituto do negocio.\n\n## Leitura cruzada com fontes oficiais\n\n- Documentation center: `https://docs.workwithplus.com/wiki?4674%2CDocumentationCenterWelcomeText%2C=`\n- Security: `https://docs.workwithplus.com/com.wiki.wiki?1060,Security=`\n- Filter Prompt: `https://docs.workwithplus.com/com.wiki.wiki?646,,=`\n- GAM Backend Packaged: `https://docs.workwithplus.com/wiki?4586,GAM+Backend+Packaged,Article=`\n- Add menu items: `https://docs.workwithplus.com/wiki?2182=`\n\n## Fatos observaveis na KB\n\n- `WWPedido`, `ExportWWPedido` e `ReportWWPedido` aparecem na navegacao.\n- Existem varios objetos `WW*` e `WWMenu*`.\n- A convivencia com K2B e GAM indica que as telas WWP nao devem ser lidas isoladamente.\n\n## Uso pratico\n\nLeia este capitulo quando a pergunta for sobre:\n\n- navegacao padrao em listas e consultas\n- prompts para selecao de registros\n- seguranca em objetos gerados\n- backend empacotado e limites de customizacao",
      "relacionados": [
        "README.md",
        "04-gerado-vs-customizado.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-06-external-project-xpz-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v03-frameworks-e-padroes/03-workwithplus.md"
    },
    {
      "id": "v03-gerado-vs-customizado",
      "titulo": "Gerado vs customizado no ExternalProject",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "gerado-vs-custom",
        "extensao",
        "heuristica",
        "pattern"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Gerado vs customizado\n\n## Leitura executiva\n\nA pergunta mais importante em uma KB com frameworks fortes nao e \"o que este objeto faz?\", e sim \"quem o controla?\". Este capitulo ensina a separar objeto gerado, extensao segura e customizacao real.\n\n## Heuristicas praticas\n\n| Sinal | Leitura mais segura |\n| --- | --- |\n| Nome `K2B*` com caminho de `K2BTools` | Alto sinal de camada gerada ou estruturante |\n| Nome `WW*`, `ExportWW*`, `ReportWW*` | Alto sinal de WorkWithPlus |\n| Nome `GAM*` ou caminho relacionado a autenticacao/permissao | Alto sinal de identidade e acesso |\n| Objeto `pr*` ou `API*` com dominio de negocio | Pode ser customizado mesmo que chame frameworks |\n| Presenca em `nav_objs.xml` sem `K2B` ou `WWP` | Nao implica customizacao pura; precisa cruzar com caminho e contexto |\n\n## Regras de extensao\n\n- Se o objeto e gerado por padrao, preferir manter a geracao pelo padrao.\n- Se o objeto e customizado, documentar o ponto de extensao antes de modificar.\n- Se a tela e empacotada, a customizacao pode estar limitada ao que o fornecedor permite.\n- Se o nome sugere negocio, nao assumir liberdade total sobre o desenho.\n\n## Uso pratico\n\nEste e o capitulo que o leitor deve usar antes de decidir se algo entra em um dossie tecnico, em uma analise de risco ou em uma futura mudanca de codigo.",
      "relacionados": [
        "README.md",
        "01-genexus-e-gam.md",
        "02-k2btools-e-aries.md",
        "03-workwithplus.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v03-frameworks-e-padroes/04-gerado-vs-customizado.md"
    },
    {
      "id": "v03-frameworks-e-padroes",
      "titulo": "GeneXus, GAM, K2BTools e WorkWithPlus como padroes de leitura",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "frameworks",
        "padroes",
        "gerado-vs-custom"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Frameworks e padroes\n\n## Leitura executiva\n\nEste volume traduz os sinais do ExternalProject para uma linguagem de framework. O objetivo e responder \"o que isto significa\" sem abandonar a evidencia local.\n\nAqui o portal ensina a reconhecer quando algo e GeneXus puro, quando algo e GAM, quando algo e K2BTools, quando algo e WorkWithPlus, e quando um objeto customizado esta apenas vestido por um padrao.\n\n## Capitulos\n\n- [GeneXus e GAM](01-genexus-e-gam.md)\n- [K2BTools e Aries](02-k2btools-e-aries.md)\n- [WorkWithPlus](03-workwithplus.md)\n- [Gerado vs customizado](04-gerado-vs-customizado.md)\n\n## Leitura cruzada obrigatoria\n\nPara cada framework principal, o portal cruza:\n\n1. O que a KB local mostra.\n2. O que a documentacao oficial diz.\n3. Como isso se aplica ao ExternalProject.\n4. O que ainda e hipotese.\n\n## Uso pratico\n\n- Use este volume sempre que a pergunta for \"isso parece K2B, WWP, GAM ou custom?\".\n- Se o problema for decisao concreta de manutencao, continue para o v05.\n- Se a pergunta virar \"como criar\", desvie para o v07 e depois para a trilha de stack correta.",
      "relacionados": [
        "../README.md",
        "../v01-fundamentos/README.md",
        "../v02-atlas-external-project/README.md",
        "../v07-fundamentos-de-autoria/README.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v03-frameworks-e-padroes/README.md"
    },
    {
      "id": "portal-genexus-v04-01",
      "titulo": "Ponto de Partida para Leitura Operacional",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "evidencia",
        "leitura-operacional"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Ponto de Partida\n\n## Leitura executiva\n\nToda investigacao no ExternalProject deve comecar pela mesma sequencia: `model.ini`, `knowledgebase.connection`, `nav_objs.xml`, `iar_objs.xml`, `UserControls`, `CSSLibraries`, e depois o espelho de objetos gerados ou exportados. Isso evita conclusoes apressadas e deixa claro o que veio do ambiente e o que veio de um objeto especifico.\n\n## Sequencia recomendada\n\n1. Leia `model.ini` para confirmar versao, tema, security e recursos K2B/GAM.\n2. Rode `inspect_genexus_kb.py` para obter um resumo estruturado.\n3. Use `search_nav_objects.py` para responder perguntas de cobertura e familia.\n4. Leia o dossie da KB para interpretar os sinais encontrados.\n5. Volte ao XPZ apenas quando a resposta depender do conteudo interno do export.\n\n## O que costuma ser confirmado cedo\n\n- `IntegratedSecurityLevel=SecurityHigh`\n- `PWFEnableGamRolesSynchronization=Yes`\n- `K2BToolsStatus=Active` ou a variacao `Inactive` em blocos diferentes da configuracao\n- `Theme=AriesCustom`\n- `K2BTools.DesignSystems.Aries.MasterPage1_VerticalMenu`\n- `GAM` como data store\n- `UserControls` com `data001`\n\n## O que ainda pede cautela\n\n- nomes de objetos com cara de framework podem ser customizados\n- objetos `WW*` podem ser WorkWithPlus, mas ainda precisam de contexto\n- um sinal de `K2B` no nome nao prova que o objeto esteja ativo em producao\n- uma referencia em `nav_objs.xml` nao prova que o comportamento final seja o esperado\n\n## Quando parar a leitura\n\n- Se a analise ja permitiu classificar a familia do objeto.\n- Se o restante da resposta depende de fonte oficial ou de leitura no XPZ.\n- Se as evidencias locais estao contradizendo uma conclusao anterior.\n\n## Uso pratico\n\n- Use este capitulo como checklist curto antes de abrir qualquer leitura mais profunda da KB.\n- Se a decisao principal ainda estiver ambigua, siga para as matrizes operacionais.",
      "relacionados": [
        "02-matrizes-operacionais.md",
        "03-troubleshooting.md"
      ],
      "fontes_principais": [
        "../../guias/genexus-kb-readonly-playbook.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../../utilitarios/inspect_genexus_kb.py",
        "../../../utilitarios/search_nav_objects.py"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v04-operacao-e-diagnostico/01-ponto-de-partida.md"
    },
    {
      "id": "portal-genexus-v04-02",
      "titulo": "Matrizes Operacionais",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "matriz",
        "diagnostico",
        "decisao"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Matrizes Operacionais\n\n## Leitura executiva\n\nEste capitulo concentra as matrizes de decisao do portal. Ele existe para reduzir idas e vindas entre KB, XPZ, utilitarios e documentacao oficial quando a pergunta pratica e \"qual fonte abre primeiro?\".\n\n## KB vs XPZ vs documentacao oficial\n\n| Pergunta | KB local | XPZ | Docs oficiais |\n| --- | --- | --- | --- |\n| Tema, security, data store, recursos | Melhor fonte | Nao e a primeira escolha | Ajuda a interpretar o sinal |\n| Estrutura de objeto e familia | Sinais fortes via `nav_objs.xml` | Complementa o export | Nao confirma a instancia local |\n| Comportamento gerado pelo framework | Indicios locais e de nomes | Pode revelar fonte interna | Define a regra esperada |\n| Decisao de extensao | Ajuda a localizar o ponto | Mostra o objeto fonte | Diz o limite correto do padrao |\n\n## Generic vs K2B vs WWP\n\n| Sinal principal | Trilha recomendada | Nao misturar com |\n| --- | --- | --- |\n| sem pattern confirmado | `generic` | receitas especificas de stack |\n| `AriesCustom`, `K2BTools Active`, `K2BFSG*`, `K2BListAll*` | `k2b` | instalacao `GeneXus18` com WWP |\n| `WorkWithPlusDS`, `WWPBaseObjects*`, `DynamicForms*`, `GAMWW*` | `wwp` | instalacao `Genexus U14 K2B Tools` |\n\n## Gerado vs customizado\n\n| Sinal | Leitura | Confianca |\n| --- | --- | --- |\n| `K2B*`, `GAM*`, `WW*` padronizados | tendencia a framework | sinal forte |\n| nome de negocio com `K2B` no caminho | pode ser custom sobre padrao | sinal fraco a forte, conforme contexto |\n| objeto sem familias e fora dos namespaces conhecidos | custom | confirmado por exclusao |\n| pasta ou arquivo de instancia gerada | gerado, mas pode ter extensao | confirmado apenas para a instancia |\n\n## Menu / permissao / GAM / K2B\n\n| Sinal local | O que sugere | Observacao |\n| --- | --- | --- |\n| `K2BFSG.FastStartGAMMenuLoader` | menu inicial carregado por K2B e GAM | olhar junto com `K2BListAllMenusInitializations` |\n| `K2BListAllStaticMenus` | menu estatico da plataforma | costuma ser parte da orquestracao |\n| `prCRUDGAMMenu` | integracao de permissao/menu custom | geralmente e ponto de adaptacao |\n| `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu` | ponte entre GAM e menu K2B | indica convivencia entre estruturas |\n| `MenuGeneral`, `Menu`, `EntityManagerMenu` | custom com participacao de padrao | precisa leitura de contexto para fechar a conclusao |\n\n## Skill / utilitario / leitura manual\n\n| Precisa de... | Use primeiro | Use depois |\n| --- | --- | --- |\n| resumo rapido da KB | `inspect_genexus_kb.py` | dossie |\n| busca por objeto em navegacao | `search_nav_objects.py` | leitura manual do arquivo alvo |\n| rastreio de export XPZ | `inspect_xpz.py` | `analyze_aurora_erp_xpz.py` |\n| resposta explicativa com contexto | leitura manual dos dossies | docs oficiais |\n| decisao de extensao ou manutencao | skill + portal | verificacao no XPZ ou KB |\n| escolha de stack | `catalogar_objetos_autoria.py` + v07 | v08 ou v09 |\n\n## Regra de ouro\n\nSe uma pergunta pode ser respondida por um utilitario read-only, use o utilitario antes de abrir o KB manualmente.\nSe a pergunta depende do significado do padrao, use a doc oficial para fechar a interpretacao.\n\n## Uso pratico\n\n- Use estas matrizes quando a escolha da fonte ou da trilha de investigacao ainda nao estiver clara.\n- Combine este capitulo com o v05 quando a pergunta vier em formato de caso real.",
      "relacionados": [
        "01-ponto-de-partida.md",
        "03-troubleshooting.md",
        "../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../guias/genexus-kb-readonly-playbook.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../../utilitarios/inspect_genexus_kb.py",
        "../../../utilitarios/search_nav_objects.py"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v04-operacao-e-diagnostico/02-matrizes-operacionais.md"
    },
    {
      "id": "portal-genexus-v04-03",
      "titulo": "Troubleshooting e Sintomas",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "troubleshooting",
        "sintomas",
        "risco"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Troubleshooting e Sintomas\n\n## Leitura executiva\n\nEste capitulo organiza sintomas comuns em uma linguagem curta de diagnostico. O objetivo nao e adivinhar a causa raiz, e sim reduzir hipoteses ruins e apontar a proxima verificacao com mais retorno.\n\n## Menu e permissao\n\n- Se o menu aparece misturado entre `custom`, `K2B` e `WWP`, nao conclua erro por si so.\n- Primeiro verifique se a ponte `GAM` esta presente e se o menu foi carregado por orquestracao K2B.\n- Depois busque o objeto especifico no `nav_objs.xml` e compare com o dossie.\n\n## Gerado ou custom\n\n- Se o objeto tem nome de framework, mas o comportamento ainda parece negocio, trate como hibrido ate prova em contrario.\n- Se a navegacao mostra `K2BTools.Comments.*` ou `K2BTools.Notifications.*`, isso e um forte sinal de area de plataforma.\n- Se o objeto aparece apenas em export ou nomenclatura, mas nao no index, a confianca cai.\n\n## Quando uma conclusao esta fraca\n\n- quando o sinal vem so de nome\n- quando o sinal vem de uma unica pagina ou fonte\n- quando o artefato local nao confirma o comportamento\n- quando o documento externo fala do padrao, mas nao da instancia local\n\n## Quando vale subir a profundidade\n\n- menu/permissao quebrando\n- duvida sobre onde customizar sem perder compatibilidade\n- conflito entre XPZ e KB\n- objeto de negocio com aparencia de framework\n\n## Saida padrao para um diagnostico bom\n\n1. O que foi confirmado localmente.\n2. O que foi inferido com boa confianca.\n3. Qual fonte oficial reforca a leitura.\n4. O que ainda precisa de verificacao manual.\n\n## Uso pratico\n\n- Use este capitulo quando a pergunta vier como sintoma, estranheza ou risco, e nao como um objeto claramente delimitado.\n- Depois volte para as matrizes operacionais ou para o caso guiado que melhor encaixar o problema.",
      "relacionados": [
        "01-ponto-de-partida.md",
        "02-matrizes-operacionais.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v04-operacao-e-diagnostico/03-troubleshooting.md"
    },
    {
      "id": "portal-genexus-v04",
      "titulo": "Operacao e Diagnostico",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "operacao",
        "diagnostico",
        "kb-readonly"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Volume 4 - Operacao e Diagnostico\n\n## Leitura executiva\n\nEste volume responde a pergunta pratica: o que olhar primeiro quando a KB pede diagnostico, decisao ou comparacao entre fontes.\nEle transforma os sinais do ExternalProject em rotas de leitura e em matrizes de decisao.\n\n## O que este volume cobre\n\n- ponto de partida para qualquer investigacao\n- matrices para escolher entre KB, XPZ, docs oficiais, utilitario ou leitura manual\n- comparacao de sinais entre gerado e customizado\n- sintomas comuns de menu, permissao, GAM, K2B e WWP\n- limites do que o portal pode afirmar com confianca\n\n## Capitulos\n\n1. [Ponto de partida](01-ponto-de-partida.md)\n2. [Matrizes operacionais](02-matrizes-operacionais.md)\n3. [Troubleshooting](03-troubleshooting.md)\n\n## Uso pratico\n\n- Use `inspect_genexus_kb.py` quando a pergunta for sobre a KB como estrutura.\n- Use `search_nav_objects.py` quando o problema for nome, familia ou caminho de navegacao.\n- Use `inspect_xpz.py` quando o foco for o export do XPZ e sua superficie de objetos.\n- Use o playbook quando a pergunta for \"como ler sem mexer\".\n- Use `catalogar_objetos_autoria.py` e `montar_matriz_confianca.py` quando a pergunta for de autoria com separacao por stack.",
      "relacionados": [
        "01-ponto-de-partida.md",
        "02-matrizes-operacionais.md",
        "03-troubleshooting.md",
        "../v07-fundamentos-de-autoria/README.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../guias/genexus-kb-readonly-playbook.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v04-operacao-e-diagnostico/README.md"
    },
    {
      "id": "portal-genexus-v05-01",
      "titulo": "Menu e Permissoes",
      "stack_profile": "generic",
      "frameworks": [
        "gam",
        "k2btools",
        "genexus"
      ],
      "tags": [
        "menu",
        "permissao",
        "gam"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Menu e Permissoes\n\n## Leitura executiva\n\nEste caso guiado resolve o caminho mais recorrente do projeto: descobrir se um problema de menu nasce de visibilidade, permissao, carga inicial ou ponte entre K2B e GAM.\n\n## Como ler o problema\n\nQuando a duvida e \"por que um menu aparece ou nao aparece\", a primeira pergunta e se o caminho veio do GAM, do K2B ou de um objeto custom.\nNo ExternalProject, a evidencia local mostra convivencia entre `K2BFSG.*`, `WW*` e objetos custom de menu.\n\n## Sequencia pratica\n\n1. Busque o nome no `nav_objs.xml`.\n2. Verifique se ha familia `k2b`, `wwp`, `gam` ou `custom`.\n3. Compare com o dossie e com o `model.ini`.\n4. Identifique se o carregamento do menu acontece por orquestracao do K2B ou por codigo proprio.\n\n## Sinais que merecem mais atencao\n\n- `K2BListAllMenusInitializations`\n- `K2BListAllStaticMenus`\n- `K2BFSG.FastStartGAMMenuLoader`\n- `K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu`\n- `prCRUDGAMMenu`\n\n## Uso pratico\n\nAo final, a resposta deve dizer se o problema esta em:\n- carga do menu\n- permissao GAM\n- ponte K2B\n- extensao custom",
      "relacionados": [
        "05-quando-abrir-o-que.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../../utilitarios/search_nav_objects.py",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v05-casos-guiados/01-menu-permissoes.md"
    },
    {
      "id": "portal-genexus-v05-02",
      "titulo": "Classificacao de Objeto",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "k2btools",
        "workwithplus",
        "gam"
      ],
      "tags": [
        "classificacao",
        "gerado",
        "custom"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Classificacao de Objeto\n\n## Leitura executiva\n\nEste caso guiado serve para classificar rapidamente um objeto como framework, custom ou hibrido antes de aprofundar a leitura. A meta aqui e evitar conclusoes precipitadas baseadas apenas em prefixo.\nNo catalogo forte de `XPZ`, essa classificacao virou quatro dimensoes diferentes: `tipo declarado`, `familia semantica`, `papel de framework` e `capacidade de mutacao`.\n\n## Regra curta\n\nSe o nome e o caminho apontam para `K2B`, `WWP` ou `GAM`, o objeto provavelmente pertence a uma camada de framework.\nSe o objeto nao entra nessas familias, mas referencia essas camadas, ele tende a ser custom sobre padrao.\nIsso nao substitui a familia GeneXus base nem a evidencia do `XPZ`; nome sugestivo sozinho nao e semantica forte.\n\n## Ordem de classificacao\n\n1. `nav_objs.xml`\n2. `model.ini`\n3. dossie da KB\n4. fonte oficial do framework\n5. leitura do objeto interno, se ainda necessario\n\n## Sinais uteis\n\n- `WWPedido`, `ExportWWPedido`, `ReportWWPedido` indicam trilha WWP.\n- `K2BTools.Notifications.*` e `K2BTools.Comments.*` indicam trilha K2B.\n- `K2BFSG.*` normalmente aponta para orquestracao.\n- `MenuGeneral`, `Menu`, `EntityManagerMenu` aparecem como custom com convivio de padrao.\n- `WWPBaseObjects.*`, `WorkWithPlus.DynamicForms.*`, `PessoaWW` e `SolicitacaoServicoWW` indicam trilha WWP.\n- `GAMWW*` costuma ser GAM operando dentro do ecossistema WWP, nao K2B.\n- `Transaction` com `Business Component` e `IntegratedSecurityPermissionPrefix` deve ser lida como familia GeneXus base mais papel de negocio.\n- `Procedure` com `Source` forte e `MainProgram` pode ser catalogada sem confundir fonte com framework.\n- `Web Panel`, `Web Master Panel`, `SDT`, `Domain` e `Data Provider` continuam familias GeneXus, mesmo quando convivem com `GAM`, `K2B` ou `WWP`.\n\n## Uso pratico\n\nFale sempre em termos de:\n- `confirmado`\n- `sinal forte`\n- `sinal fraco`\n- `desconhecido`\n\nQuando estiver em `XPZ`, acrescente:\n- `familia semantica`\n- `papel de framework`\n- `capacidade de mutacao`\n\nDepois de classificar:\n- se for `k2b`, siga para o v08\n- se for `wwp`, siga para o v09\n- se ainda nao houver stack claro, fique no v07",
      "relacionados": [
        "03-customizacao-pattern.md",
        "../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md",
        "../v08-trilha-k2btools/01-k2b-authoring.md",
        "../v09-trilha-workwithplus/01-wwp-authoring.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../../utilitarios/search_nav_objects.py",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v05-casos-guiados/02-classificacao-objeto.md"
    },
    {
      "id": "portal-genexus-v05-03",
      "titulo": "Customizacao Sem Quebrar Pattern",
      "stack_profile": "generic",
      "frameworks": [
        "k2btools",
        "workwithplus",
        "genexus"
      ],
      "tags": [
        "pattern",
        "customizacao",
        "extensao"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Customizacao Sem Quebrar Pattern\n\n## Leitura executiva\n\nEste caso guiado existe para proteger a manutencao: primeiro identificar a fronteira do pattern, depois decidir o ponto certo de extensao. Isso reduz o risco de alterar artefatos gerados sem necessidade.\n\n## Regra central\n\nSe o framework gerou o objeto, a extensao correta e no ponto de extensibilidade do framework, nao em uma copia manual do gerado.\nIsso vale ainda mais para K2BTools e WorkWithPlus, onde a compatibilidade do padrao depende da manutencao pelo proprio pattern.\nIsso tambem vale para a escolha da instalacao: extensao `k2b` so no laboratorio `k2b`, extensao `wwp` so no laboratorio `wwp`.\n\n## Onde olhar antes de editar\n\n- instancias do pattern no dossie\n- `Events` ou pontos de extensao documentados\n- capas de menu, notificacao e UI do K2B\n- o que o XPZ mostra sobre a origem do objeto\n\n## Sinais de risco\n\n- editar diretamente objeto gerado\n- misturar custom com gerado sem registrar a razao\n- perder o vinculo com o pattern base\n- assumir que qualquer artefato com nome de framework pode ser editado do mesmo jeito\n\n## Uso pratico\n\nSe a customizacao pode ser feita sem desligar o pattern, prefira isso.\nSe o ajuste exige sair do pattern, documente a ruptura explicitamente e mantenha o motivo visivel.\nSe houver duvida sobre qual pattern esta no controle, volte ao selector do v07 antes de editar qualquer coisa.",
      "relacionados": [
        "02-classificacao-objeto.md",
        "../v08-trilha-k2btools/01-k2b-authoring.md",
        "../v09-trilha-workwithplus/01-wwp-authoring.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../analises/2026-04-06-external-project-xpz-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v05-casos-guiados/03-customizacao-pattern.md"
    },
    {
      "id": "portal-genexus-v05-04",
      "titulo": "APIs e GenericLoadRoutine",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "api",
        "dadoscarga",
        "carga"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# APIs e GenericLoadRoutine\n\n## Leitura executiva\n\nO `GenericLoadRoutine` e um bom exemplo de objeto que pede leitura cruzada entre XPZ, KB e dossie.\nEle aparece como parte do dominio de carga e seguranca, mas nao deve ser tratado como objeto isolado.\n\n## Como decidir o foco\n\n- Se a pergunta for sobre o conteudo interno do export, use o XPZ.\n- Se a pergunta for sobre o efeito da KB ou do pattern, use a KB e o dossie.\n- Se a pergunta for sobre a superficie exposta, use o `nav_objs.xml` e o index gerado.\n\n## Sinais observados no ExternalProject\n\n- `APIAtulizaClienteEmpresas`\n- `prAPIClienteEmpresaCRUD`\n- `GenericLoadRoutine`\n- `K2BEntityServices` como recorrencia de padrao de servico\n\n## Regra de seguranca\n\nNuma analise read-only, o objetivo nao e editar a carga, e sim entender como ela se organiza.\nSe a pergunta pede alteracao, o portal deve apontar para a skill de XPZ e para o utilitario certo, nunca para edicao manual da fonte.\n\n## Uso pratico\n\n- Use este capitulo quando a pergunta combinar integracao, carga inicial, permissao e export XPZ.\n- Se houver necessidade de alteracao, saia do portal e siga a skill de XPZ com o utilitario apropriado.",
      "relacionados": [
        "05-quando-abrir-o-que.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-06-external-project-xpz-dossie.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md"
    },
    {
      "id": "portal-genexus-v05-05",
      "titulo": "Quando Abrir KB, XPZ ou Docs Oficiais",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "fontes",
        "decisao",
        "leitura"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Quando Abrir KB, XPZ ou Docs Oficiais\n\n## Leitura executiva\n\nEste caso guiado encurta a decisao de fonte. Ele existe para evitar abrir camadas demais e para deixar claro quando a KB local, o XPZ ou a documentacao oficial tem prioridade.\n\n## Regras objetivas\n\n- Abra a KB quando a pergunta for sobre configuracao, navegacao, recursos e sinais da instancia local.\n- Abra o XPZ quando a pergunta for sobre conteudo exportado ou detalhe de um objeto carregado no pacote.\n- Abra a documentacao oficial quando a pergunta for sobre o comportamento esperado do framework.\n- Abra o v07 quando a pergunta for sobre criar algo e o stack ainda nao estiver definido.\n- Abra o v08 ou v09 quando a pergunta for de autoria e a KB ja tiver confirmado `k2b` ou `wwp`.\n\n## Sinais de escolha\n\n| Se a duvida e... | Comece por... |\n| --- | --- |\n| tema, security, data stores | KB |\n| objeto de dominio dentro do export | XPZ |\n| menu, permissao, padrao, geracao | docs oficiais |\n| \"o que eu posso alterar sem quebrar?\" | docs oficiais + KB |\n| \"como encontrar esse objeto rapido?\" | utilitario + KB |\n\n## Regra de fechamento\n\nSe a fonte local e a fonte oficial discordam, nao chute.\nRegistre o conflito, mostre a confianca e diga o que ainda falta verificar.\n\n## Uso pratico\n\n- Use este capitulo como arbitro de fonte antes de aprofundar uma investigacao longa.\n- Quando houver conflito entre fontes, registre a divergencia e a proxima verificacao, nao a conclusao final.",
      "relacionados": [
        "01-menu-permissoes.md",
        "04-apis-dadoscarga.md",
        "../v07-fundamentos-de-autoria/README.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../guias/genexus-kb-readonly-playbook.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v05-casos-guiados/05-quando-abrir-o-que.md"
    },
    {
      "id": "portal-genexus-v05",
      "titulo": "Casos Guiados",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "casos-guiados",
        "decisao"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Volume 5 - Casos Guiados\n\n## Leitura executiva\n\nEste volume transforma o conhecimento do portal em caminhos de decisao.\nAqui a pergunta nao e \"o que existe\", mas \"o que eu faco com isso\".\n\n## Casos incluidos\n\n1. menu e permissoes\n2. classificacao de objeto\n3. customizacao sem quebrar pattern\n4. APIs e GenericLoadRoutine\n5. quando abrir KB, XPZ ou docs oficiais\n\n## Uso pratico\n\n- Se a pergunta e operacional, comece aqui.\n- Se a pergunta e de interpretacao do framework, confira o v03 depois.\n- Se a pergunta e de fonte, faca a ponte com o v06.\n- Se a pergunta tiver resposta diferente em `k2b` e `wwp`, use este volume apenas para escolher a trilha e entao desca para v08 ou v09.",
      "relacionados": [
        "01-menu-permissoes.md",
        "02-classificacao-objeto.md",
        "03-customizacao-pattern.md",
        "04-apis-dadoscarga.md",
        "05-quando-abrir-o-que.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../guias/genexus-kb-readonly-playbook.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v05-casos-guiados/README.md"
    },
    {
      "id": "portal-genexus-v06-01",
      "titulo": "Catalogo de Fontes",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "fontes",
        "catalogo",
        "oficial",
        "comunidade"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Catalogo de Fontes\n\n## Leitura executiva\n\nEste catalogo consolida as fontes do portal com a mesma classificacao de camada, compatibilidade e data de consulta. Ele existe para separar base normativa, pratica validada e apoio comunitario sem misturar pesos.\nEle tambem sustenta o catalogo forte de `XPZ`, porque cada regra de classificacao, papel de framework e extracao semantica precisa apontar para uma fonte versionada e rastreavel.\nNo estado atual, a fonte de verdade machine-readable e `../../referencias/corpus-docs-oficiais-manifest.json`. Este apendice e a projecao humana do nucleo oficial canonico e pode incluir material suplementar fora do manifest, desde que isso fique explicito nas tabelas.\nO JSON regeneravel sai de `python utilitarios/ingestar_docs_oficiais.py --json`, a busca local fica disponivel em `python utilitarios/buscar_docs_oficiais.py --query \"<termo>\" --json`, com filtros por `framework_role` e `compatibility`, e o validador contratual agora confere se toda entrada canonica aparece nas projecoes humanas obrigatorias.\n\n## Camadas de fonte\n\n- `oficial`: documentacao normativa do fornecedor.\n- `pratica validada`: material oficial com orientacao de uso e exemplos mais aplicados.\n- `comunidade`: casos reais, foruns e respostas pontuais para cenarios especificos.\n\n## GeneXus\n\n| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |\n| --- | --- | --- | --- | --- | --- |\n| GeneXus objects | `https://wiki.genexus.com/commwiki/wiki?1866,Table+of+contents:GeneXus+objects=` | 2026-04-07 | oficial | GeneXus 18/17 conforme pagina | porta de entrada para `Transaction`, `Procedure`, `API`, `Data Provider`, `Domain`, `SDT`, `Web Panel` e `Web Master Panel` |\n| Procedure Source | `https://wiki.genexus.com/commwiki/wiki?6664,Procedure+Source=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | ajuda a ler marcadores de `Procedure`, ordem de execucao e estrutura da fonte |\n| Transaction object | `https://wiki.genexus.com/commwiki/wiki?48636,Category:Transaction+object+(GeneXus+16+or+prior)=` | 2026-04-07 | oficial | GeneXus 16 e anteriores listados | descreve a base conceitual de `Transaction`, incluindo estrutura, regras e UI |\n| Type property (in Web Panels and Transactions) | `https://wiki.genexus.com/commwiki/wiki?10444,Type+property+(in+Web+Panels+and+Transactions)=` | 2026-04-07 | oficial | GeneXus 18/17 conforme pagina | diferencia `Web Panel`, `Web Master Panel` e `Web Component` |\n| API object - ListCustomers service definition and declaration | `https://docs.genexus.com/en/wiki?50051,API+object+-+ListCustomers+service+definition+and+declaration` | 2026-04-07 | oficial | GeneXus 18 conforme pagina | mostra o mapeamento entre servico exposto e implementacao interna em `API object` |\n| Business Component property | `https://wiki.genexus.com/commwiki/wiki?9548,Business+Component+property=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | reforca a leitura de `Business Component` em `Transaction` |\n| GeneXus KB Preferences | `https://wiki.genexus.com/commwiki/wiki?54588,Category%3AKnowledge+Base+Preferences+%28GeneXus+17+Upgrade+7+or+prior%29` | 2026-04-08 | oficial | GeneXus 17/18 conforme pagina | ancora oficial do nucleo canonico para preferencias da KB, separando configuracao de ambiente de logica de objeto |\n| Preferences | `https://docs.genexus.com/en/wiki?7109,Category:Preferences` | 2026-04-07 | oficial | GeneXus docs atuais | contextualiza a familia de preferencias da KB, ambientes e geradores |\n| Applying property changes | `https://docs.genexus.com/en/wiki?17719,Applying+property+changes` | 2026-04-07 | oficial | GeneXus docs atuais | ajuda a ler alteracoes de configuracao como reflexo de preferencia de design-time |\n| Tools - Options - Knowledge Base | `https://wiki.genexus.com/commwiki/wiki?6775,Tools+-+Options+-+Knowledge+Base=` | 2026-04-07 | oficial | GeneXus 18 e anteriores listados | confirma propriedades da KB e alerta sobre objetos internos gerados |\n| Enable Integrated Security property | `https://wiki.genexus.com/commwiki/wiki?14706,Enable+Integrated+Security+property=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | confirma a ativacao de seguranca integrada e a criacao do data store GAM |\n| Integrated Security Level property | `https://docs.genexus.com/en/wiki?15214,Integrated+Security+Level+property` | 2026-04-07 | oficial | GeneXus docs atuais | explica o efeito do nivel de autenticacao/autorizacao na KB |\n| Login Object for Web property | `https://wiki.genexus.com/commwiki/wiki?15590,Login+Object+for+Web+property=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | explica o objeto de login web chamado automaticamente quando a sessao expira ou nao existe |\n| GAM - Getting Started | `https://wiki.genexus.com/commwiki/wiki?19946,GAM+-+Getting+Started=` | 2026-04-07 | pratica validada | GeneXus 18/17/16 conforme pagina | resume o fluxo automatico de autenticacao/autorizacao com GAM ativo |\n| Managing GAM Repositories and GAM Applications in GX development time | `https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | explica cenarios de repositorio e aplicacao GAM em desenvolvimento |\n| GAM repository management in GeneXus | `https://wiki.genexus.com/commwiki/wiki?15769,GAM+repository+management+in+GeneXus=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | ajuda a separar repositorio, aplicacao e configuracao de ambiente |\n| GAM - Repository Connections | `https://wiki.genexus.com/commwiki/wiki?16150,GAM+-+Repository+Connections=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | esclarece a conexao de repositorio usada pelo GAM |\n| GAM - Initialize Metadata option | `https://wiki.genexus.com/commwiki/wiki?16287,GAM+-+Initialize+Metadata+option=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | mostra o papel da inicializacao de metadados no ciclo de build |\n| GAM - Applications (GeneXus 18 Upgrade 6 or prior) | `https://wiki.genexus.com/commwiki/wiki?57690,GAM+-+Applications+(GeneXus+18+Upgrade+6+or+prior)=` | 2026-04-07 | oficial | GeneXus 18 conforme pagina | explica como aplicacoes GAM agrupam permissoes e se relacionam com objetos da KB |\n| GAM - Applications Registration option | `https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | mostra que o registro de aplicacoes e uma etapa propria da integracao com GAM |\n| GAM - Repository | `https://wiki.genexus.com/commwiki/wiki?17568,GAM+-+Repository=` | 2026-04-07 | oficial | GeneXus 18/17/16 conforme pagina | define a estrutura do repositorio GAM |\n\n## K2BTools\n\n| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |\n| --- | --- | --- | --- | --- | --- |\n| K2BTools patterns | `https://wiki.k2btools.com/k2btools/wiki?21467%2CK2BTools+patterns=` | 2026-04-07 | oficial | K2BTools wiki | separa `K2BEntityServices`, `K2BPrompt` e `K2BMenu` como patterns distintos |\n| K2BEntityServices Settings | `https://wiki.k2btools.com/k2btools/wiki?20441%2CK2BEntityServices+Settings=` | 2026-04-07 | oficial | K2BTools wiki | mostra que parte do comportamento de services depende de configuracao central da KB |\n| Creating application menus using the GAM integration module | `https://wiki.k2btools.com/k2btools/wiki?21267,Creating+application+menus+using+the+GAM+integration+module=` | 2026-04-07 | oficial | K2BTools com integracao GAM | ancora canonica para o papel `menu_gam_bridge` na camada K2B + GAM |\n| How to show the menu in your application | `https://wiki.k2btools.com/k2btools/wiki?20750%2CHow+to+show+the+menu+in+your+application=` | 2026-04-07 | oficial | K2BTools wiki | ancora canonica para `menu_initializer`, com foco na entrada do menu por `K2BGetUserMenu` |\n| Creating an Entity Services instance | `https://wiki.k2btools.com/k2btools/wiki?22151%2CCreating+an+Entity+Services+instance=` | 2026-04-07 | oficial | K2BTools 16/15/14 conforme pagina | ancora canonica para `entity_services` e para o aviso de nao editar o gerado a mao |\n| Services builder basic concepts | `https://wiki.k2btools.com/k2btools/servlet/wiki?22802%2CServices+builder+basic+concepts=` | 2026-04-07 | pratica validada | K2BTools atual conforme pagina | descreve definicao de servicos e geracao de procedures/SDTs |\n| Aries sample applications | `https://wiki.k2btools.com/k2btools/wiki?22496,Aries+sample+applications` | 2026-04-07 | oficial | Aries / Design System | ancora canonica para o papel `design_system_aries` na camada visual e de navegacao |\n\n## WorkWithPlus\n\n| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |\n| --- | --- | --- | --- | --- | --- |\n| WorkWithPlus for Web | `https://docs.workwithplus.com/web` | 2026-04-07 | oficial | WWP web atual | mapeia design system wizard, user zones, user code, services layer, security e prompt |\n| How To add Menu Items | `https://docs.workwithplus.com/wiki?2182,How+To+add+Menu+Items,` | 2026-04-07 | oficial | WWP web atual | inclui o topico de adicionar itens de menu na infraestrutura WWP |\n| Filter Prompt | `https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=` | 2026-04-07 | oficial | WWP web atual | explica o prompt/filtro oficial usado para selecao de registros e dialogs de busca |\n| GAM + WorkWithPlus | `https://docs.workwithplus.com/wiki?60%2CToc%3AGAM+%2B+WorkWithPlus%2C=` | 2026-04-07 | oficial | WWP + GAM | explica protecao de objetos, acoes, links, tabs e atributos via GAM |\n| GAM Backend Packaged | `https://docs.workwithplus.com/wiki?4586%2CGAM+Backend+Packaged%2CArticle=` | 2026-04-07 | oficial | WorkWithPlus com GeneXus e GAM | ancora canonica para `base_objects_infrastructure`, incluindo backend empacotado, limite de customizacao e efeito na compilacao |\n| Runtime Design Settings | `https://docs.workwithplus.com/wiki?4321%2CRuntime+Design+Settings%2CArticle=` | 2026-04-07 | oficial | WorkWithPlus for Web | complemento oficial do nucleo canonico para ajustes de runtime e superficies dinamicas de design |\n| Difference between versions | `https://docs.workwithplus.com/com.wiki.hshowversionsdifferences?2525%2C33%2C34%2C0%2C=` | 2026-04-07 | pratica validada | WorkWithPlus conforme pagina | ajuda a rastrear impacto de design system wizard, templates e customizacoes reaplicadas |\n\n## Comunidade\n\n| Fonte | URL | Data de consulta | Camada | Compatibilidade | Uso |\n| --- | --- | --- | --- | --- | --- |\n| Sublevel grid preload | `https://stackoverflow.com/questions/59850323/how-to-preload-with-data-a-sublevel-grid-in-genexus` | 2026-04-07 | comunidade | depende da versao e do padrao | serve como referencia contextual, nao como norma |\n\n## Uso pratico\n\n- Antes de citar uma fonte externa, confira neste catalogo em que camada ela entra.\n- Se uma conclusao depender apenas de comunidade, marque a leitura como apoio contextual, nao como prova central.",
      "relacionados": [
        "02-glossario.md",
        "04-heuristicas.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../referencias/corpus-docs-oficiais-manifest.json",
        "https://wiki.genexus.com/commwiki/wiki?6775,Tools+-+Options+-+Knowledge+Base=",
        "https://wiki.genexus.com/commwiki/wiki?18685,Managing+GAM+Repositories+and+GAM+Applications+in+GX+development+time=",
        "https://wiki.k2btools.com/k2btools/wiki?21267,Creating+application+menus+using+the+GAM+integration+module="
      ],
      "kb_exemplars": [],
      "tipo": "apendice",
      "caminho": "documentacao/portal-genexus/v06-referencias-e-apendices/01-catalogo-fontes.md"
    },
    {
      "id": "portal-genexus-v06-02",
      "titulo": "Glossario",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "glossario",
        "termos"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Glossario\n\n## Leitura executiva\n\nEste glossario estabiliza o vocabulario do portal. Ele existe para reduzir ambiguidades entre KB, XPZ, pattern, framework, menu, permissao e outras palavras que costumam variar de sentido.\n\n## Termos principais\n\n- `KB`: knowledge base GeneXus.\n- `XPZ`: export da KB usado como pacote de leitura ou edicao.\n- `GAM`: GeneXus Access Manager.\n- `K2BTools`: conjunto de pads e objetos de plataforma usados no ExternalProject.\n- `WorkWithPlus`: camada de produtividade e experiencia visual.\n- `nav_objs.xml`: index de objetos de navegacao.\n- `iar_objs.xml`: index auxiliar de objetos e tabelas.\n- `DataStore GAM`: data store dedicado a seguranca e identidade.\n- `Aries`: design system K2B presente na KB local.\n\n## Classificacao de confianca\n\n- `confirmado`: evidenciado por arquivo ou fonte direta.\n- `sinal forte`: muito provavel, mas ainda dependente de contexto.\n- `sinal fraco`: util para explorar, mas nao fecha conclusao.\n- `desconhecido`: ainda sem base suficiente.\n\n## Uso pratico\n\n- Use este glossario quando um termo estiver sendo usado com sentidos concorrentes na KB, no XPZ ou na doc oficial.\n- Em respostas futuras, prefira o vocabulario definido aqui para manter consistencia.",
      "relacionados": [
        "01-catalogo-fontes.md",
        "04-heuristicas.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "apendice",
      "caminho": "documentacao/portal-genexus/v06-referencias-e-apendices/02-glossario.md"
    },
    {
      "id": "portal-genexus-v06-03",
      "titulo": "FAQ",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "faq",
        "perguntas"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# FAQ\n\n## Leitura executiva\n\nEste FAQ cobre as perguntas que tendem a se repetir ao usar o portal, os utilitarios e as skills. Ele foi pensado para consulta curta, sem substituir os volumes mais detalhados.\n\n## Quando usar `inspect_genexus_kb.py`?\n\nQuando a pergunta for sobre a KB como estrutura, nao sobre o conteudo de um objeto isolado.\n\n## Quando usar `search_nav_objects.py`?\n\nQuando a pergunta for sobre nome, familia, caminho de navegacao ou cobertura de uma classe de objetos.\n\n## Quando usar o XPZ?\n\nQuando a resposta depende do export, da origem do objeto ou da superficie que saiu da KB.\n\n## Quando escolher `k2b` ou `wwp`?\n\nUse `k2b` quando a KB apontar para `AriesCustom`, `K2BTools Active` ou objetos `K2BFSG*`.\nUse `wwp` quando a KB apontar para `WorkWithPlusDS`, `WWPBaseObjects*`, `DynamicForms*` ou `GAMWW*`.\n\n## Quando confiar em `WW*`?\n\nQuando o `nav_objs.xml` confirma a familia e o dossie reforca que o objeto pertence a trilha WorkWithPlus.\n\n## Quando nao concluir de primeira?\n\nQuando a evidencia vier so de nome, so de documento externo, ou so de uma descricao parcial.\n\n## Uso pratico\n\n- Use este FAQ como atalho antes de abrir um volume inteiro.\n- Se a pergunta nao estiver respondida aqui, escolha o volume correspondente pelo portal central.",
      "relacionados": [
        "04-heuristicas.md",
        "../v07-fundamentos-de-autoria/README.md"
      ],
      "fontes_principais": [
        "../../guias/genexus-kb-readonly-playbook.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "apendice",
      "caminho": "documentacao/portal-genexus/v06-referencias-e-apendices/03-faq.md"
    },
    {
      "id": "portal-genexus-v06-04",
      "titulo": "Heuristicas e Tabelas Rapidas",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "heuristica",
        "tabela-rapida"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Heuristicas e Tabelas Rapidas\n\n## Leitura executiva\n\nEste capitulo resume atalhos de classificacao e acao. Ele nao substitui a evidencia local, mas ajuda a iniciar a leitura certa com menos atrito.\nNo catalogo forte de `XPZ`, essas heuristicas servem como triagem, nao como prova final: o que decide mesmo e a evidencia do objeto, o tipo declarado e o papel de framework.\n\n## Heuristicas\n\n- Se o nome e o caminho parecem framework, classifique como framework ate ver o contrario.\n- Se o comportamento parece negocio mas usa trilha K2B ou WWP, trate como hibrido.\n- Se a pergunta e sobre seguranca ou menu, comece no GAM e no K2B juntos.\n- Se a pergunta e sobre extensao segura, procure o ponto documentado pelo framework antes de editar qualquer coisa.\n- Se a KB mostrar `WorkWithPlusDS` e `WWPBaseObjects*`, trate a superficie como `wwp`.\n- Se a KB mostrar `AriesCustom` e `K2BTools Active`, trate a superficie como `k2b`.\n- Se a decisao envolver criacao, escolha o stack antes do objeto.\n- Se estiver em `XPZ`, distinga sempre `tipo declarado`, `familia semantica`, `papel de framework` e `capacidade de mutacao`.\n- `API*` no nome nao basta para `api`; faca o extrator provar que a fonte e de servico.\n- `menu` no nome nao basta para `menu_or_pattern`; confirme a trilha com fonte, namespace e papel.\n- `Procedure`, `Transaction`, `Data Provider`, `Web Panel`, `Web Master Panel`, `SDT` e `Domain` continuam sendo familias GeneXus base mesmo quando coexistem com framework.\n\n## Tabela rapida de acao\n\n| Sintoma | Acao inicial |\n| --- | --- |\n| menu nao aparece | `nav_objs.xml` + `model.ini` + dossie |\n| permissao duvidosa | GAM + K2B + dossie |\n| objeto parece gerado | classificar pela familia antes de abrir o XPZ |\n| objeto de carga | XPZ + KB + utilitario read-only |\n| duvida sobre fonte | v06 + docs oficiais |\n| catalogo precisa de confianca | procure `classification`, `semantic_profile` e `framework_profile` no `XPZ` |\n\n## Regra final\n\nSe a pergunta pode ser respondida com a trilha mais curta e segura, nao abra camadas desnecessarias.\nO portal existe para reduzir retrabalho, nao para aumentar a superficie de leitura.\n\n## Uso pratico\n\n- Use estas heuristicas como primeira triagem, nao como conclusao automatica.\n- Quando a resposta depender de ownership ou pattern, volte ao v03 antes de fechar a analise.",
      "relacionados": [
        "01-catalogo-fontes.md",
        "02-glossario.md",
        "03-faq.md",
        "../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "apendice",
      "caminho": "documentacao/portal-genexus/v06-referencias-e-apendices/04-heuristicas.md"
    },
    {
      "id": "portal-genexus-v06",
      "titulo": "Referencias e Apendices",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "referencias",
        "apendices"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Volume 6 - Referencias e Apendices\n\n## Leitura executiva\n\nEste volume existe para acelerar consulta e consolidar a base normativa do portal.\nEle liga fontes, termos, perguntas recorrentes e heuristicas de uso com foco em recuperacao rapida.\n\n## Capitulos\n\n1. [Catalogo de fontes](01-catalogo-fontes.md)\n2. [Glossario](02-glossario.md)\n3. [FAQ](03-faq.md)\n4. [Heuristicas e tabelas rapidas](04-heuristicas.md)\n\n## Uso pratico\n\n- Use este volume como fechamento rapido para consulta de termos, fontes e respostas repetidas.\n- Quando uma pagina do portal citar regra externa ou conceito curto, este e o volume de apoio imediato.\n- Ao montar uma resposta operacional, confirme aqui se a fonte e oficial, pratica validada do fornecedor ou comunidade.",
      "relacionados": [
        "01-catalogo-fontes.md",
        "02-glossario.md",
        "03-faq.md",
        "04-heuristicas.md",
        "../v07-fundamentos-de-autoria/README.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v06-referencias-e-apendices/README.md"
    },
    {
      "id": "v07-stack-selector-e-perfis",
      "titulo": "Stack selector e perfis de autoria",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "stack-selector",
        "generic-gx",
        "k2b",
        "wwp"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Stack selector e perfis\n\n## Leitura executiva\n\nToda resposta operacional comec\u0327a decidindo a trilha. O projeto assume tres perfis e recusa qualquer mistura entre `k2b` e `wwp`.\n\n## Fatos observaveis\n\n- `ExternalProject` aponta para `AriesCustom`, `K2BTools Active` e instalacao `Genexus U14 K2B Tools`.\n- `ExternalProject` aponta para `WorkWithPlusDS`, superficie extensa `WWPBaseObjects`/`DynamicForms` e instalacao `GeneXus18`.\n- Ambas as KBs usam `GAM`, mas isso nao autoriza misturar patterns.\n\n## Inferencias e confianca\n\n- `confirmado`: quando tema, instalacao e objetos de framework apontam para o mesmo stack.\n- `sinal forte`: quando o tema ou a superficie de objetos ja bastam para orientar a trilha.\n- `desconhecido`: quando a KB nao mostra sinais suficientes e a decisao precisa ficar em `generic`.\n\n## Leitura cruzada com fontes externas\n\n- GeneXus oficial define o objeto e a semantica neutra.\n- K2BTools e WorkWithPlus entram apenas quando a KB e a instalacao real confirmam o pattern.\n- Comunidade entra como apoio para edge cases, nao para decidir stack.\n\n## Riscos e limites\n\n- Misturar `K2BTools` e `WorkWithPlus` na mesma receita pode levar a customizacao quebrada, geracao inconsistente e interpretacao errada da KB.\n- Conteudo `generic` nao substitui a validacao na trilha real.\n\n## Uso pratico\n\n1. Rode `python utilitarios/verificar_perfis_genexus.py --json`.\n2. Rode `python utilitarios/catalogar_objetos_autoria.py --kb-dir \"<kb_dir>\" --stack <perfil>`.\n3. Se a KB rejeitar o stack pedido, nao force: troque de trilha ou volte para `generic`.",
      "relacionados": [
        "README.md",
        "02-transactions-e-bc.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../README.md",
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md"
    },
    {
      "id": "v07-transactions-e-bc",
      "titulo": "Transactions e Business Components",
      "stack_profile": "generic",
      "frameworks": [
        "genexus"
      ],
      "tags": [
        "transaction",
        "business-component",
        "generic-gx"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Transactions e Business Components\n\n## Leitura executiva\n\nUse `Transaction` quando a KB precisa definir estrutura persistente e regras ligadas ao dado. Use `Business Component` quando a mesma estrutura precisa ser manipulada por codigo com validacao consistente.\n\n## Receita de criacao\n\n1. Defina a entidade como `Transaction`.\n2. Ative `Business Component=True` quando a entidade precisar ser manipulada por `Procedure`, `API` ou carga.\n3. Mantenha a modelagem neutra aqui; a camada `k2b` ou `wwp` entra depois, na superficie de tela e pattern.\n\n## Quando usar / quando nao usar\n\n- Use `Transaction` para mestre-detalhe, regras, integridade e persistencia.\n- Use `BC` para salvar, validar e expor a transacao por codigo.\n- Nao use `BC` como desculpa para esconder regra de negocio em pattern.\n\n## Exemplares reais do ExternalProject e ExternalProject\n\n- `ExternalProject`: `Pessoa` + `Pessoa_BC`, `SolicitacaoServico` + `SolicitacaoServico_BC`.\n- `ExternalProject`: superficies de negocio consumidas por `WWPedido` e APIs custom.\n\n## Leitura cruzada com fontes externas\n\n- GeneXus oficial sobre `Business Component variables methods` e `Update`.\n- K2B/WWP nao mudam a semantica base do `BC`; mudam a camada de autoria e apresentacao.\n\n## Riscos e limites\n\n- Criar `BC` sem pensar na API de uso costuma espalhar salvamentos pouco previsiveis.\n- Em trilhas com pattern, editar o objeto gerado e diferente de editar a transacao base.\n\n## Uso pratico\n\n- Se a pergunta for \"entidade e fluxo persistente ou servico/orquestracao?\", comece por aqui.\n- Se a resposta envolver UI ou pattern, desca depois para v08 ou v09.",
      "relacionados": [
        "README.md",
        "03-procedures-e-apis.md",
        "../v08-trilha-k2btools/01-k2b-authoring.md",
        "../v09-trilha-workwithplus/01-wwp-authoring.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v07-fundamentos-de-autoria/02-transactions-e-bc.md"
    },
    {
      "id": "v07-procedures-e-apis",
      "titulo": "Procedures e APIs",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam"
      ],
      "tags": [
        "procedure",
        "api",
        "generic-gx"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Procedures e APIs\n\n## Leitura executiva\n\n`Procedure` resolve calculo, batch, regra de negocio e orquestracao. `API` e um contrato de exposicao; em GeneXus ela costuma se apoiar em `Procedure`, `BC`, `SDT` e regras de seguranca.\n\n## Receita de criacao\n\n1. Defina se a rotina e batch, regra, facade de API ou integracao.\n2. Isole entrada e saida com variaveis/SDTs antes de pensar em UI.\n3. Use `BC` quando a API precisar persistir com validacao padrao.\n4. Prenda seguranca e contexto fora da regra central sempre que possivel.\n\n## Quando usar / quando nao usar\n\n- Use `Procedure` para processos fechados e reutilizaveis.\n- Use `API` quando houver contrato externo, serializacao e versionamento.\n- Nao confunda `Procedure` de pattern com regra de negocio autoral.\n\n## Exemplares reais do ExternalProject e ExternalProject\n\n- `ExternalProject`: `prAPIClienteEmpresaCRUD`, `APIAtulizaClienteEmpresas`.\n- `ExternalProject`: `WhatsAppAPI`, `FaleConoscoAPI`.\n\n## Leitura cruzada com fontes externas\n\n- GeneXus oficial define a categoria `Procedure`.\n- As trilhas `k2b` e `wwp` podem chamar essas rotinas, mas nao substituem a arquitetura da `Procedure`.\n\n## Riscos e limites\n\n- APIs coladas em objetos de tela ficam dificeis de testar.\n- Procedures que conhecem demais o pattern viram codigo fragil a regeneracao.\n\n## Uso pratico\n\n- Se o nome comeca com `pr` ou termina com `API`, valide aqui primeiro qual o papel real do objeto.",
      "relacionados": [
        "README.md",
        "02-transactions-e-bc.md",
        "04-data-providers-sdts-e-telas.md",
        "../v08-trilha-k2btools/01-k2b-authoring.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v07-fundamentos-de-autoria/03-procedures-e-apis.md"
    },
    {
      "id": "v07-data-providers-sdts-e-telas",
      "titulo": "Data Providers, SDTs e telas",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "data-provider",
        "sdt",
        "tela",
        "generic-gx"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Data Providers, SDTs e telas\n\n## Leitura executiva\n\nUse `Data Provider` para montar estrutura de dados e cargas. Use `SDT` para contrato interno/externo. Use tela apenas quando houver interacao humana real; e so depois escolha se a superficie sera `k2b`, `wwp` ou custom.\n\n## Receita de criacao\n\n1. Pergunte se a necessidade e dados, interacao ou ambos.\n2. Se for dados estruturados, comece por `SDT` + `Data Provider`.\n3. Se for tela, defina antes se a base e neutra, `k2b` ou `wwp`.\n\n## Quando usar / quando nao usar\n\n- `Data Provider`: carga, serializacao, estrutura composta.\n- `SDT`: contrato e desacoplamento.\n- Tela custom: quando o fluxo nao cabe em pattern.\n- Tela com pattern: quando produtividade e consistencia sao prioridade e a trilha do stack esta confirmada.\n\n## Exemplares reais do ExternalProject e ExternalProject\n\n- `ExternalProject`: `GenericLoadRoutine` como referencia de carga orientada a estrutura.\n- `ExternalProject`: `WorkWithPlus.DynamicForms.*`, `PessoaWW`, `SolicitacaoServicoWW`.\n\n## Leitura cruzada com fontes externas\n\n- GeneXus oficial sobre `Data Provider property`.\n- WorkWithPlus documenta `Filter Prompt` e `Working without base table`.\n- K2B entra como pattern de superficie, nao como substituto do `Data Provider`.\n\n## Riscos e limites\n\n- Misturar carga, regra e UI no mesmo objeto piora a reutilizacao.\n- Em `wwp`, `DynamicForms` tem semantica propria e precisa ficar na trilha correta.\n\n## Uso pratico\n\n- Se a duvida for entre `GenericLoadRoutine`, `Data Provider` e uma tela de administracao, comece separando dado de interacao.",
      "relacionados": [
        "README.md",
        "03-procedures-e-apis.md",
        "../v08-trilha-k2btools/01-k2b-authoring.md",
        "../v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md"
    },
    {
      "id": "v07-validacao-build-e-gxtest",
      "titulo": "Validacao, build e GXtest",
      "stack_profile": "generic",
      "frameworks": [
        "genexus"
      ],
      "tags": [
        "validacao",
        "gxtest",
        "laboratorio",
        "generic-gx"
      ],
      "confianca": "sinal forte",
      "fonte_tipo": "portal",
      "texto": "# Validacao, build e GXtest\n\n## Leitura executiva\n\nO projeto considera confiavel apenas o aprendizado que deixa rastro verificavel. Em autoria GeneXus isso significa, no minimo, declarar a instalacao correta, o laboratorio correto e o metodo de validacao.\n\n## Receita de validacao\n\n1. Confirme a instalacao com `python utilitarios/verificar_perfis_genexus.py --json`.\n2. Registre o stack do laboratorio.\n3. Escolha um criterio objetivo:\n   - abertura/geracao no laboratorio correto\n   - validacao por smoke check\n   - teste com `GXtest` quando couber\n4. Nunca valide `k2b` na instalacao `wwp`, nem o contrario.\n\n## Quando usar / quando nao usar\n\n- Use sempre antes de declarar que um fluxo de autoria esta pronto.\n- Nao use validacao de um stack para justificar receita do outro.\n\n## Exemplares reais do ExternalProject e ExternalProject\n\n- `ExternalProject` referencia a instalacao `Genexus U14 K2B Tools`.\n- `ExternalProject` referencia `GeneXus18`.\n\n## Leitura cruzada com fontes externas\n\n- `GXtest` e um apoio de automacao, nao substituto de criterio arquitetural.\n- A documentacao oficial de GeneXus continua sendo a base normativa do que testar.\n\n## Riscos e limites\n\n- Nem todo fluxo de GeneXus e automatizavel por CLI pura.\n- Quando isso acontecer, o projeto exige checklist manual fechado e evidencias locais.\n\n## Uso pratico\n\n- Use este capitulo como gate final antes de publicar uma receita nova na academia.",
      "relacionados": [
        "README.md",
        "01-stack-selector-e-perfis.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md"
    },
    {
      "id": "v07-laboratorios-generic-e-segregacao",
      "titulo": "Laboratorios generic e segregacao",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam"
      ],
      "tags": [
        "laboratorio",
        "generic-gx",
        "segregacao"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Laboratorios generic e segregacao\n\n## Leitura executiva\n\nEste capitulo e o espaco neutro da academia. Ele serve para praticar autoria GeneXus sem instalar receitas de pattern nem misturar stacks, deixando a decisao final para os volumes especializados.\n\n## Cenarios de laboratorio\n\n1. Monte uma `Transaction` simples com uma `Business Component` e valide a persistencia apenas pela semantica do objeto.\n2. Modele uma `Procedure` com `SDT` de entrada e saida e confirme que a orquestracao nao depende de tela ou wizard.\n3. Use `Data Provider` para montar uma carga e confirme a separacao entre estrutura e interface.\n4. Defina um `SDT` reutilizavel para contrato de entrada e saida.\n5. Crie uma `API` simples sobre `Procedure` e documente o contrato antes da tela.\n6. Modele uma tela custom sem base table apenas quando houver interacao humana real.\n7. Separe explicitamente regra de validacao, persistencia e apresentacao.\n8. Encerre o cenario com um checklist de validacao que ainda nao depende de pattern.\n\n## Receita de segregacao\n\n1. Declare o laboratorio como `generic` antes de escrever qualquer objeto.\n2. Escolha o tipo de objeto pela necessidade funcional, nao pela camada visual.\n3. Se aparecer uma exigencia de pattern, pare e migre a tarefa para v08 ou v09.\n4. Mantenha este capitulo livre de caminhos de instalacao e de referencias a stack especifico.\n\n## Riscos e limites\n\n- O laboratorio generic nao autoriza copiar objetos gerados de outra trilha.\n- Aprender aqui ajuda na modelagem, mas nao substitui a validacao no stack real.\n\n## Uso pratico\n\n- Use este capitulo quando o problema ainda estiver em aberto.\n- Depois que o stack estiver confirmado, siga para a trilha especializada correta.",
      "relacionados": [
        "README.md",
        "01-stack-selector-e-perfis.md",
        "02-transactions-e-bc.md",
        "03-procedures-e-apis.md",
        "04-data-providers-sdts-e-telas.md"
      ],
      "fontes_principais": [
        "README.md",
        "01-stack-selector-e-perfis.md",
        "05-validacao-build-e-gxtest.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v07-fundamentos-de-autoria/06-laboratorios-generic-e-segregacao.md"
    },
    {
      "id": "v07-fundamentos-de-autoria",
      "titulo": "Fundamentos de Autoria GeneXus",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam"
      ],
      "tags": [
        "autoria",
        "stack-selector",
        "generic-gx"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Volume 7 - Fundamentos de autoria\n\n## Leitura executiva\n\nEste volume e a porta de entrada para qualquer tarefa de criacao em GeneXus. Ele cobre o que e neutro de GeneXus, ensina como escolher o stack correto e fixa a regra dura do projeto: `K2BTools` e `WorkWithPlus` jamais entram na mesma receita.\n\n## Perfis de stack\n\n- `generic`: conceito neutro de GeneXus, sem assumir pattern.\n- `k2b`: autoria ancorada em `ExternalProject` e na instalacao `C:\\Program Files (x86)\\Genexus U14 K2B Tools`.\n- `wwp`: autoria ancorada em `ExternalProject` e na instalacao `C:\\Program Files (x86)\\GeneXus\\GeneXus18`.\n\n## Capitulos\n\n1. [Stack selector e perfis](01-stack-selector-e-perfis.md)\n2. [Transactions e Business Components](02-transactions-e-bc.md)\n3. [Procedures e APIs](03-procedures-e-apis.md)\n4. [Data Providers, SDTs e telas](04-data-providers-sdts-e-telas.md)\n5. [Validacao, build e GXtest](05-validacao-build-e-gxtest.md)\n6. [Laboratorios generic e segregacao](06-laboratorios-generic-e-segregacao.md)\n\n## Uso pratico\n\n- Se voce ainda nao sabe se a tarefa pede `k2b` ou `wwp`, comece aqui.\n- Se a escolha do objeto estiver clara, use este volume para decidir entre `Transaction`, `Procedure`, `Data Provider`, `SDT`, `API` ou tela.\n- Se a tarefa precisar de pratica sem pattern, use o laboratorio generic antes de cair na trilha especializada.\n- Depois da decisao, desca para a trilha especifica em v08 ou v09.",
      "relacionados": [
        "../README.md",
        "01-stack-selector-e-perfis.md",
        "02-transactions-e-bc.md",
        "03-procedures-e-apis.md",
        "04-data-providers-sdts-e-telas.md",
        "05-validacao-build-e-gxtest.md",
        "06-laboratorios-generic-e-segregacao.md",
        "../v08-trilha-k2btools/README.md",
        "../v09-trilha-workwithplus/README.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../guias/genexus-kb-readonly-playbook.md",
        "../v03-frameworks-e-padroes/README.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md"
    },
    {
      "id": "v08-k2b-authoring",
      "titulo": "Autoria com K2BTools",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "k2b",
        "pattern",
        "aries",
        "external-project"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Autoria com K2BTools\n\n## Leitura executiva\n\nNo stack `k2b`, a regra principal e preservar a fronteira entre objeto base, configuracao do pattern e customizacao segura. `ExternalProject` mostra um ambiente hibrido onde `K2BTools` orquestra menu, seguranca e parte da superficie, enquanto objetos de negocio e APIs continuam custom.\n\n## Fatos observaveis\n\n- Tema ativo `AriesCustom`.\n- `K2BToolsStatus=Active`.\n- Objetos relevantes: `K2BFSG.FastStartGAMMenu`, `K2BListAllMenusInitializations`, `K2BListAllStaticMenus`, `WWPedido`, `prAPIClienteEmpresaCRUD`.\n\n## Inferencias e confianca\n\n- `confirmado`: o stack do `ExternalProject` e `k2b`.\n- `sinal forte`: `WWPedido` e correlatos mostram superficie de consulta/export acoplada ao ecossistema do projeto.\n\n## Leitura cruzada com fontes externas\n\n- K2BTools patterns: quando instanciar, regenerar e visualizar preview.\n- Entity Services: quando usar como infraestrutura e nao como deposito de regra de negocio.\n\n## Riscos e limites\n\n- Editar artefato gerado como se fosse objeto autoral pode ser perdido na proxima regeneracao.\n- Tentar portar recipe `k2b` para `wwp` quebra o contrato do projeto.\n\n## Uso pratico\n\n- Para telas e manutencao de entidade, comece pela transacao e depois verifique a camada de pattern.\n- Para estudo de caso, use `WWPedido` como superficie e `prAPIClienteEmpresaCRUD` como contraponto de codigo custom.",
      "relacionados": [
        "README.md",
        "02-k2b-menu-e-security.md",
        "../v07-fundamentos-de-autoria/02-transactions-e-bc.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md"
    },
    {
      "id": "v08-k2b-menu-e-security",
      "titulo": "Menu, seguranca e GAM com K2B",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "k2b",
        "menu",
        "permissao",
        "gam"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Menu, seguranca e GAM com K2B\n\n## Leitura executiva\n\nNa trilha `k2b`, menu e seguranca devem ser lidos juntos. `K2BFSG.FastStartGAMMenu` e os objetos `K2BListAll*` formam a espinha de inicializacao e visibilidade, com `GAM` como backbone de acesso.\n\n## Fatos observaveis\n\n- `K2BFSG.FastStartGAMMenu`\n- `K2BListAllMenusInitializations`\n- `K2BListAllStaticMenus`\n- datastore `GAM` presente\n\n## Inferencias e confianca\n\n- `confirmado`: o fluxo de menu do estudo de caso e k2b+gam.\n- `sinal forte`: qualquer alteracao de visibilidade precisa ser validada contra startup, permissoes e inicializacao.\n\n## Leitura cruzada com fontes externas\n\n- GAM applications registration.\n- Entity Services e patterns K2B relacionados a menu e infraestrutura.\n\n## Riscos e limites\n\n- Esconder item de menu nao implica bloquear URL.\n- Permissao em `GAM` sem acoplamento ao startup continua incompleta.\n\n## Uso pratico\n\n- Se o pedido for \"entender menu/permissoes\", use primeiro este capitulo.\n- Se o pedido for \"criar\" algo nessa area, mantenha a trilha presa ao laboratorio `k2b`.",
      "relacionados": [
        "README.md",
        "01-k2b-authoring.md",
        "../v05-casos-guiados/01-menu-permissoes.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md"
    },
    {
      "id": "v08-laboratorio-k2b-e-segregacao",
      "titulo": "Laboratorio K2B e segregacao",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "laboratorio",
        "k2b",
        "segregacao"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Laboratorio K2B e segregacao\n\n## Leitura executiva\n\nEste laboratorio existe para exercitar K2BTools com isolamento real. A regra e simples: qualquer ajuste pratico precisa permanecer dentro do stack `k2b`, com menu, seguranca e objetos custom observados de fora para dentro.\n\n## Cenarios de laboratorio\n\n1. Abra o laboratorio dedicado e confirme `K2BToolsStatus=Active` antes de tocar em qualquer objeto.\n2. Faca uma mudanca pequena de menu, regenere a superficie `K2BListAll*` e valide que a customizacao continua fora do gerado.\n3. Verifique um caminho de seguranca em `K2BFSG.FastStartGAMMenu` sem editar o artefato base.\n4. Coloque uma `Procedure` ou API custom ao lado do pattern para garantir que a regra de negocio continue desacoplada.\n5. Exercite uma tela de negocio apoiada por `WWPedido` sem tratar a superficie `WW` como regra do pattern.\n6. Valide a convivencia entre API custom e menu/seguranca do stack.\n7. Teste um fluxo de carga ou inicializacao sem copiar objetos gerados para o laboratorio.\n8. Feche o laboratorio registrando o que e gerado, o que e custom e o que continua hipotese.\n\n## Receita de segregacao\n\n1. Trate `K2BTools` e `GAM` como dependencias obrigatorias do laboratorio.\n2. Preserve a separacao entre gerado e autoral.\n3. Se o pedido exigir outra trilha, interrompa o laboratorio e volte para o selector.\n4. Registre toda prova pratica no laboratorio dedicado antes de considerar a tarefa pronta.\n\n## Riscos e limites\n\n- Alterar objeto gerado quebra a reproducibilidade do laboratorio.\n- Menu visivel nao equivale a permissao valida sem checagem de acesso.\n\n## Uso pratico\n\n- Use este capitulo quando o stack ja estiver confirmado como `k2b`.\n- Consulte o volume generic apenas para decidir o tipo de objeto quando a tarefa ainda estiver ambigua.",
      "relacionados": [
        "README.md",
        "01-k2b-authoring.md",
        "02-k2b-menu-e-security.md",
        "../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md"
      ],
      "fontes_principais": [
        "README.md",
        "01-k2b-authoring.md",
        "02-k2b-menu-e-security.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v08-trilha-k2btools/03-laboratorio-k2b-e-segregacao.md"
    },
    {
      "id": "v08-trilha-k2btools",
      "titulo": "Trilha K2BTools",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "k2b",
        "external-project",
        "autoria"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Volume 8 - Trilha K2BTools\n\n## Leitura executiva\n\nEsta trilha traduz o conhecimento do `ExternalProject` para autoria segura com `K2BTools`. Ela assume instalacao dedicada em `C:\\Program Files (x86)\\Genexus U14 K2B Tools` e trata `K2BFSG`, `K2BListAll*`, `GenericLoadRoutine`, `WWPedido` e APIs custom como estudos de caso centrais.\n\n## Regras da trilha\n\n- KB exemplar: `C:\\KBs\\ExternalProject`\n- Instalacao alvo: `C:\\Program Files (x86)\\Genexus U14 K2B Tools`\n- Laboratorio alvo: `artefatos/temporarios/laboratorios/gx18u14-k2btools/`\n- Nunca reutilizar receita desta trilha na instalacao `wwp`\n\n## Capitulos\n\n1. [Autoria com K2BTools](01-k2b-authoring.md)\n2. [Menu, seguranca e GAM com K2B](02-k2b-menu-e-security.md)\n3. [Laboratorio K2B e segregacao](03-laboratorio-k2b-e-segregacao.md)\n\n## Uso pratico\n\n- Use este volume quando o stack ja estiver confirmado como `k2b`.\n- Use o laboratorio dedicado para qualquer ajuste que precise de prova pratica de segregacao.\n- Se a tarefa for de leitura apenas, combine com o atlas do `ExternalProject`.",
      "relacionados": [
        "../v07-fundamentos-de-autoria/README.md",
        "01-k2b-authoring.md",
        "02-k2b-menu-e-security.md",
        "03-laboratorio-k2b-e-segregacao.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-07-external-project-kb-inspecao.md",
        "../../analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v08-trilha-k2btools/README.md"
    },
    {
      "id": "v09-wwp-authoring",
      "titulo": "Autoria com WorkWithPlus",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "wwp",
        "workwith",
        "externalproject",
        "master-page"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Autoria com WorkWithPlus\n\n## Leitura executiva\n\nNo stack `wwp`, a superficie de autoria se apoia em `WWPBaseObjects`, Work With customizados e recursos de produtividade do pattern. `ExternalProject` mostra isso com nitidez em `PessoaWW`, `SolicitacaoServicoWW`, `WWPBaseObjects.WorkWithPlusMasterPage` e `WWPBaseObjects.LoadMenu_GAMMenu`.\n\n## Fatos observaveis\n\n- Tema ativo `WorkWithPlusDS`.\n- Muitos objetos `WWPBaseObjects.*`.\n- `PessoaWW`, `PessoaWWExport`, `SolicitacaoServicoWW`, `SolicitacaoServicoWWGetFilterData`.\n\n## Inferencias e confianca\n\n- `confirmado`: `ExternalProject` e um estudo de caso `wwp`.\n- `sinal forte`: superficies `WW` custom e `WWPBaseObjects` precisam ser lidas como camadas diferentes, nao como a mesma coisa.\n\n## Leitura cruzada com fontes externas\n\n- WorkWithPlus for Web.\n- Working without base table.\n- Filter Prompt e seguranca com GAM.\n\n## Leitura cruzada com evidencia local\n\n- `2026-04-08-externalproject-autoria-wwp.md`\n- `2026-04-08-externalproject-kb-authoring-dossie.md`\n\n## Riscos e limites\n\n- Tentar portar patterns ou nomenclatura `k2b` para esse stack so gera ruido.\n- Nem todo objeto `WW` e framework; muitos sao objetos de negocio apoiados pelo pattern.\n\n## Uso pratico\n\n- Use `PessoaWW` e `SolicitacaoServicoWW` como exemplares de tela de negocio.\n- Use `WWPBaseObjects.*` como exemplares de infraestrutura do pattern.",
      "relacionados": [
        "README.md",
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../analises/2026-04-08-externalproject-kb-authoring-dossie.md",
        "02-wwp-prompts-e-dynamic-forms.md",
        "../v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../analises/2026-04-08-externalproject-kb-authoring-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md"
    },
    {
      "id": "v09-wwp-prompts-dynamic-forms",
      "titulo": "Prompts, Dynamic Forms e menu GAM",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "wwp",
        "prompt",
        "dynamic-forms",
        "gam"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Prompts, Dynamic Forms e menu GAM\n\n## Leitura executiva\n\nEsta e a parte mais especifica da trilha `wwp`. `ExternalProject` traz um conjunto extenso de `WorkWithPlus.DynamicForms.*`, prompts e menu GAM carregado por `WWPBaseObjects.LoadMenu_GAMMenu`.\n\n## Fatos observaveis\n\n- `WorkWithPlus.DynamicForms.WWP_FormWW`\n- `WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC`\n- `WorkWithPlus.DynamicForms.WWP_DF_LoadFormDefinition`\n- `WWPBaseObjects.LoadMenu_GAMMenu`\n- `GAMWWUsers`, `GAMWWRoles`, `GAMWWAppMenus`\n\n## Inferencias e confianca\n\n- `confirmado`: Dynamic Forms e menu GAM fazem parte da trilha `wwp` do estudo de caso.\n- `sinal forte`: prompts, filtros e master pages devem ser pensados junto com a infraestrutura WWP.\n\n## Leitura cruzada com fontes externas\n\n- WorkWithPlus docs para `Filter Prompt`.\n- WorkWithPlus for Web para fluxo de setup e produtividade.\n\n## Leitura cruzada com evidencia local\n\n- `2026-04-08-externalproject-autoria-wwp.md`\n- `2026-04-08-externalproject-kb-authoring-dossie.md`\n\n## Riscos e limites\n\n- Dynamic Forms traz infraestrutura propria; nao deve ser explicado com semantica `k2b`.\n- `GAMWW*` e `LoadMenu_GAMMenu` formam um ecossistema proprio de menu e seguranca.\n\n## Uso pratico\n\n- Se a tarefa mencionar `Prompt`, `Dynamic Forms`, `WWPBaseObjects` ou `GAMWW*`, este e o primeiro capitulo da trilha.",
      "relacionados": [
        "README.md",
        "01-wwp-authoring.md",
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../analises/2026-04-08-externalproject-kb-authoring-dossie.md",
        "../v05-casos-guiados/01-menu-permissoes.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../analises/2026-04-08-externalproject-kb-authoring-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md"
    },
    {
      "id": "v09-wwp-workwiths-de-negocio-e-filtros",
      "titulo": "Work Withs de negocio e filtros",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "workwithplus",
        "workwith",
        "filtros",
        "export",
        "externalproject"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Work Withs de negocio e filtros\n\n## Leitura executiva\n\nNo stack `wwp`, o `Work With` nao e apenas uma lista bonita. Ele e a superficie onde a regra de negocio aparece com filtro, busca, exportacao e acao de detalhe, tudo organizado por objetos gerados e por contratos claros de filtro.\n\nEm `ExternalProject`, isso aparece com muita clareza em `PessoaWW` e `SolicitacaoServicoWW`, acompanhados por seus objetos de filtro e exportacao. O que se aprende aqui nao e \"como desenhar uma tela\", e sim como separar surface, consulta, exportacao e apoio de UX sem cair em receita de `k2b`.\n\n## Evidencias ExternalProject\n\n- `PessoaWW`\n- `PessoaWWGetFilterData`\n- `PessoaWWExport`\n- `PessoaWWExportReport`\n- `SolicitacaoServicoWW`\n- `SolicitacaoServicoWWGetFilterData`\n- `SolicitacaoServicoWWExportReport`\n- `WWPBaseObjects.WWP_SearchWC`\n- `WWPBaseObjects.ManageFilters`\n- `WWPBaseObjects.SaveFilterAs`\n- `WWPBaseObjects.ExportOptions`\n- `WorkWithPlus.DynamicForms.WWP_FormWWGetFilterData`\n- `WorkWithPlus.DynamicForms.WWP_FormInstanceWWGetFilterData`\n\nEsses nomes estao no catalogo de navegacao da KB e no dossie de autoria WWP de `ExternalProject`, o que confirma que os objetos de busca, filtro e exportacao fazem parte da trilha real, nao de uma abstracao teorica.\n\n## Como ler a superficie\n\n`PessoaWW` e `SolicitacaoServicoWW` devem ser lidos como objetos de negocio orientados a consulta. Os sufixos `GetFilterData` indicam a camada que monta os dados para a tela de filtro, enquanto `Export` e `ExportReport` mostram a saida orientada a lista e relatorio.\n\n`WWP_SearchWC`, `ManageFilters` e `SaveFilterAs` nao sao \"extras\". Eles sao parte do fluxo normal do usuario WWP: buscar, refinar, salvar filtro e voltar depois ao mesmo recorte de dados.\n\n`ExportOptions` mostra que exportar e uma decisao de UX e de padrao, nao uma gambiarra local no fim do objeto. Em WWP, exportacao e parte da experiencia da lista e deve ser tratada como tal.\n\n## Receita de autoria\n\n1. Defina o objeto de negocio principal e a pergunta que ele responde.\n2. Se o uso for de lista com refinamento, crie a surface `WW` e o respectivo `GetFilterData`.\n3. Se a lista precisa de exportacao, modele a saida junto com `Export` ou `ExportReport`.\n4. Se o usuario precisa guardar o recorte, conecte `ManageFilters` e `SaveFilterAs`.\n5. Se a experiencia exigir selecao de registro, use `Prompt`/`SearchWC` do ecossistema WWP em vez de codificar a selecao do zero.\n\nEssa receita vale para o stack `wwp` apenas. Se o sinal da KB apontar para `k2b`, o capitulo correto e o volume 8, nao esta trilha.\n\n## Leitura cruzada com fontes oficiais\n\n- [WorkWithPlus for Web - Documentation Center](https://docs.workwithplus.com/servlet/com.wiki.wwpbaseobjects.home)\n- [WorkWithPlus for Web - Toc](https://docs.workwithplus.com/web)\n- [Filter Prompt](https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=)\n\nAs fontes oficiais confirmam dois pontos importantes: o ecossistema WWP organiza prompt, filtros e lista dentro de uma experiencia unica, e o prompt recomendado e o criado com WorkWithPlus, nao uma tela artesanal fora do pattern.\n\n## Riscos e limites\n\n- Nao trate `WW` como equivalente de `K2BTools.WorkWith`.\n- Nao mova a semantica de filtro para `Procedure` quando o pattern ja oferece a superficie correta.\n- Nao misture este fluxo com `Aries`, `K2BFSG` ou qualquer receita de `k2b`.\n- Nao confunda a surface de exportacao com o contrato de integracao externa.\n\n## Uso pratico\n\nUse este capitulo quando a tarefa falar de listar dados, aplicar filtro, salvar busca, exportar resultado ou escolher um registro em um prompt WWP. Se a pergunta for \"como o usuario encontra, refina e exporta?\", este e o ponto de partida certo.",
      "relacionados": [
        "README.md",
        "01-wwp-authoring.md",
        "02-wwp-prompts-e-dynamic-forms.md",
        "04-menu-perfil-e-gam-no-stack-wwp.md",
        "06-dynamic-forms-em-cenario-real.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/03-workwiths-de-negocio-e-filtros.md"
    },
    {
      "id": "v09-wwp-menu-perfil-gam",
      "titulo": "Menu, perfil e GAM no stack WWP",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "gam",
        "menu",
        "seguranca",
        "perfil",
        "workwithplus"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Menu, perfil e GAM no stack WWP\n\n## Leitura executiva\n\nNeste stack, menu nao e um bloco estatico. Em `ExternalProject`, a navegacao nasce do acoplamento entre `WorkWithPlusMasterPage`, `LoadMenu_GAMMenu` e os objetos `GAMWW*`, o que significa que a experiencia do usuario e montada a partir de roles, permissao e contexto.\n\nO aprendizado principal e simples: em `wwp`, menu e seguranca fazem parte da mesma conversa. A master page consulta o contexto, o GAM filtra o que o usuario pode ver e o WorkWithPlus entrega a moldura visual e funcional.\n\n## Evidencias ExternalProject\n\n- `WWPBaseObjects.WorkWithPlusMasterPage`\n- `WWPBaseObjects.WorkWithPlusMasterPageEmpty`\n- `WWPBaseObjects.WorkWithPlusMasterPagePrompt`\n- `WWPBaseObjects.LoadMenu_GAMMenu`\n- `WWPBaseObjects.WWPGetRoleName`\n- `WWPBaseObjects.WWP_GetLoggedUserRoles`\n- `WWPBaseObjects.LoadWWPContext`\n- `WWPBaseObjects.SetWWPContext`\n- `GAMWWUsers`\n- `GAMWWRoles`\n- `GAMWWUserPermissions`\n- `GAMWWRolePermissions`\n- `GAMWWAppMenus`\n- `GAMWWAppMenuOptions`\n- `GAMWWAppPermissions`\n\nEsses objetos aparecem no `nav_objs.xml` de `ExternalProject` e mostram uma superficie de seguranca muito mais rica do que um simples menu fixo.\n\n## Como o fluxo funciona\n\n`LoadWWPContext` e `SetWWPContext` ajudam a carregar o contexto do usuario, enquanto `WWP_GetLoggedUserRoles` e `WWPGetRoleName` permitem interpretar o perfil logado.\n\n`LoadMenu_GAMMenu` pega o menu definido no GAM e monta a navegacao de acordo com as permissoes do usuario. O par `GAMWWAppMenus` e `GAMWWAppMenuOptions` mostra que o menu existe como estrutura administrativa propria, nao como uma lista hardcoded.\n\n`WorkWithPlusMasterPage` e a moldura de renderizacao. Ela e quem encaixa prompt, topo, menu e areas auxiliares sem quebrar a semantica do stack.\n\n## Receita de autoria\n\n1. Defina primeiro a aplicacao GAM e os roles que realmente precisam existir.\n2. Modele os menus e opcoes em `GAMWWAppMenus` e `GAMWWAppMenuOptions`.\n3. Confirme que a master page WWP esta assumindo o fluxo de renderizacao.\n4. Use `LoadMenu_GAMMenu` para montar a navegacao no runtime.\n5. So depois valide se o usuario final precisa ver mais ou menos opcoes por perfil.\n\nEssa ordem importa. Se a tarefa comecar pelo layout e deixar o perfil para depois, o resultado tende a ficar fragil e dificil de manter.\n\n## Leitura cruzada com fontes oficiais\n\n- [HowTo: Define a Menu using GAM](https://wiki.genexus.com/commwiki/wiki?29681,HowTo%3A+Define+a+Menu+using+GAM=)\n- [GAM - Applications Registration option](https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=)\n- [Single Sign On in applications using GAM](https://wiki.genexus.com/commwiki/wiki?25385,Single+Sign+On+in+applications+using+GAM=)\n- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/web)\n\nAs fontes oficiais deixam explicito que o menu pode ser definido em runtime, que o registro de aplicacoes GAM pode ser forcado no rebuild e que SSO depende do uso consistente de GAM entre as aplicacoes.\n\n## Riscos e limites\n\n- Nao transforme menu em copia visual de receita `k2b`.\n- Nao trate `GAMWWAppMenus` como se fosse um simples cadastro local sem impacto no runtime.\n- Nao use a master page para esconder falhas de permissao.\n- Nao misture esta trilha com estruturas `Aries` ou `K2BFSG`.\n\n## Uso pratico\n\nUse este capitulo quando a tarefa falar de perfil, permissao, menu dinamico, page shell, role ou autenticacao integrada. Se a duvida for \"quem ve o que\", esta e a pagina certa da trilha.",
      "relacionados": [
        "README.md",
        "01-wwp-authoring.md",
        "02-wwp-prompts-e-dynamic-forms.md",
        "03-workwiths-de-negocio-e-filtros.md",
        "07-base-objects-notificacoes-e-colaboracao.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/04-menu-perfil-e-gam-no-stack-wwp.md"
    },
    {
      "id": "v09-wwp-apis-rest-integracoes",
      "titulo": "APIs REST e integracoes",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "api",
        "rest",
        "integracao",
        "procedure",
        "workwithplus"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# APIs REST e integracoes\n\n## Leitura executiva\n\n`ExternalProject` nao trata integracao como detalhe escondido. A KB tem objetos explicitamente nomeados como `API`, como `FaleConoscoAPI` e `WhatsAppAPI`, alem de procedures e helpers de integracao que orbitam esse contorno.\n\nO ponto de aprendizagem da trilha e separar interface de implementacao. Quando a integracao precisa falar com mundo externo, a borda certa e uma API GeneXus bem declarada, e nao uma tela WWP improvisada.\n\n## Evidencias ExternalProject\n\n- `FaleConoscoAPI` - classe `API`\n- `WhatsAppAPI` - classe `API`\n- `API_UniversoCondominio_Load` - classe `Procedure`\n- `newProspectFaleConcoscoApi` - implementacao de `FaleConoscoAPI`\n- `prRetornaPessoaPeloTelefone` - implementacao interna de `WhatsAppAPI`\n- `prCriaNovaSolicitacao` - implementacao interna de `WhatsAppAPI`\n- `prEnviarArquivos` - implementacao interna de `WhatsAppAPI`\n- `prCriaSolicitacaoMensagemApi` - implementacao interna de `WhatsAppAPI`\n- `BuscaViaCEP`\n- `CheckEnvioEmailCorreio`\n- `BoxPrEnviaEMail`\n- `AtualizaArquivo`\n- `AtualizaSolicitacaoMensagem`\n\nEm `FaleConoscoAPI.xml` e `WhatsAppAPI.xml`, a KB mostra objetos do tipo `API` com procedures e data providers de apoio, o que confirma uma borda de integracao real e nao um apelido casual para qualquer procedure.\n\n## Como ler REST em GeneXus\n\nUm `API` object concentra servicos semanticamente relacionados e mapeia nome externo para implementacao interna. Isso e importante porque permite estabilizar o contrato sem congelar a evolucao do codigo interno.\n\nPara integracoes simples, uma `Procedure` isolada pode ser suficiente. Quando o caso cresce em servicos relacionados, o `API` object passa a ser a embalagem correta, com anotacoes como `RestMethod` e `RestPath` quando necessario.\n\nEm `ExternalProject`, o nome do objeto ja denuncia a intencao de integracao. `FaleConoscoAPI` e `WhatsAppAPI` nao sao telas; sao portas de entrada.\n\n## Receita de autoria\n\n1. Decida se a necessidade e leitura, escrita ou orquestracao.\n2. Se houver multiplos servicos relacionados, modele um `API` object.\n3. Se o caso for pontual, use `Procedure` e mantenha o contrato pequeno.\n4. Separe transformacao de payload da regra de negocio central.\n5. Se o endpoint conversa com sistema externo, documente o formato de entrada, saida e autenticacao desde o inicio.\n\nPara a trilha `wwp`, o cuidado extra e nao misturar o papel de API com o de surface visual. API responde integracao; WWP responde experiencia do usuario.\n\n## Leitura cruzada com fontes oficiais\n\n- [API object](https://wiki.genexus.com/commwiki/wiki?46151,Category%3AAPI+object=)\n- [API object Syntax](https://wiki.genexus.com/commwiki/wiki?50879,API+object+Syntax=)\n- [API object - Update service definition and declaration](https://wiki.genexus.com/commwiki/wiki?49780,API+object+-+Update+service+definition+and+declaration=)\n- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/web)\n\nAs referencias oficiais reforcam a separacao entre interface da API e sua implementacao interna, exatamente o tipo de separacao que a KB de ExternalProject mostra nos objetos `API` e nas procedures de suporte.\n\n## Riscos e limites\n\n- Nao exponha uma tela WWP como se fosse uma API so para \"funcionar\".\n- Nao transforme um endpoint em deposito de regra visual.\n- Nao misture integracao externa com fluxo de filtro ou menu.\n- Nao use esta trilha para replicar conceitos de `k2b`; o contorno de integracao aqui e GeneXus/WWP.\n\n## Uso pratico\n\nUse este capitulo quando a tarefa falar de REST, webhook, WhatsApp, email, CEP, arquivo, orquestracao ou endpoint customizado. Se a pergunta for \"como a KB fala com fora?\", esta e a trilha certa.",
      "relacionados": [
        "README.md",
        "03-workwiths-de-negocio-e-filtros.md",
        "04-menu-perfil-e-gam-no-stack-wwp.md",
        "06-dynamic-forms-em-cenario-real.md",
        "07-base-objects-notificacoes-e-colaboracao.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/05-apis-rest-e-integracoes.md"
    },
    {
      "id": "v09-wwp-dynamic-forms-cenario-real",
      "titulo": "Dynamic Forms em cenario real",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "dynamic-forms",
        "wizard",
        "validation",
        "workwithplus",
        "externalproject"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Dynamic Forms em cenario real\n\n## Leitura executiva\n\n`ExternalProject` e particularmente rico em `Dynamic Forms`. Nao se trata de um ou dois objetos de apoio, mas de uma cadeia completa com definicao, instancia, validacao, wizard e helpers para elementos de formulario.\n\nEssa e uma das areas onde a trilha `wwp` mais precisa ser lida com cuidado, porque a semantica de `WorkWithPlus.DynamicForms` e propria do pattern. Tentar traduzir isso para um raciocinio de `k2b` so cria ruido.\n\n## Evidencias ExternalProject\n\n- `WorkWithPlus.DynamicForms.WWP_Form`\n- `WorkWithPlus.DynamicForms.WWP_Form_BC`\n- `WorkWithPlus.DynamicForms.WWP_FormInstance`\n- `WorkWithPlus.DynamicForms.WWP_FormInstance_BC`\n- `WorkWithPlus.DynamicForms.WWP_FormWW`\n- `WorkWithPlus.DynamicForms.WWP_FormInstanceWW`\n- `WorkWithPlus.DynamicForms.WWP_CreateDynamicForm`\n- `WorkWithPlus.DynamicForms.WWP_CreateDynamicValidations`\n- `WorkWithPlus.DynamicForms.WWP_DF_LoadFormDefinition`\n- `WorkWithPlus.DynamicForms.WWP_DF_SaveFormDefinition`\n- `WorkWithPlus.DynamicForms.WWP_DF_LoadFormInstance`\n- `WorkWithPlus.DynamicForms.WWP_DF_SaveFormInstance`\n- `WorkWithPlus.DynamicForms.WWP_DF_ValidateInstance`\n- `WorkWithPlus.DynamicForms.WWP_DF_Report`\n- `WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC`\n- `WorkWithPlus.DynamicForms.WWP_DF_DynamicSuggest_WC`\n- `WorkWithPlus.DynamicForms.WWP_DF_DynamicComboBox_WC`\n- `WorkWithPlus.DynamicForms.WWP_DF_AddElement`\n- `WorkWithPlus.DynamicForms.WWP_DF_Export`\n- `WorkWithPlus.DynamicForms.WWP_FormWWGetFilterData`\n- `WorkWithPlus.DynamicForms.WWP_FormInstanceWWGetFilterData`\n\nO volume e a variedade desses objetos mostram que Dynamic Forms em `ExternalProject` e uma superficie operacional completa, nao um experimento lateral.\n\n## Como o fluxo funciona\n\nA definicao do formulario vive em `WWP_Form` e `WWP_Form_BC`. A instanciacao e o uso em runtime aparecem em `WWP_FormInstance` e `WWP_FormInstance_BC`.\n\n`WWP_DF_LoadFormDefinition` e `WWP_DF_SaveFormDefinition` cuidam da definicao. `WWP_DF_LoadFormInstance` e `WWP_DF_SaveFormInstance` tratam da instancia. `WWP_DF_ValidateInstance` fecha o circuito de consistencia.\n\n`WWP_DF_Wizard_WC` ajuda a guiar a montagem do formulario, enquanto os widgets de `DynamicSuggest` e `DynamicComboBox` mostram que o pattern tem suas proprias pecas de UX e nao depende de controles custom soltos.\n\n## Cenario real de uso\n\nQuando o processo de negocio muda com frequencia, Dynamic Forms reduz retrabalho porque o contrato do formulario passa a ser modelado como dados e estrutura. Isso e muito util para formularios que precisam crescer em passos, containers e validacoes sem recriar a tela do zero a cada mudanca.\n\n`WWP_FormWWGetFilterData` e `WWP_FormInstanceWWGetFilterData` mostram que ate a busca dessas entidades usa o ecossistema WWP, e `WWP_DF_Report` mostra que a saida analitica tambem faz parte do pacote.\n\n## Receita de autoria\n\n1. Modele a definicao antes da instancia.\n2. Crie os elementos e as validacoes no fluxo WWP, nao em tela artesanal.\n3. Separe wizard, renderizacao e persistencia.\n4. Trate a instancia como dado de negocio, nao como uma copia da tela.\n5. Use os helpers de `DynamicSuggest`, `DynamicComboBox` e report quando eles ja existirem no pattern.\n\nSe a tarefa for \"um formulario que precisa mudar sem reescrever a UX inteira\", Dynamic Forms e a escolha natural desta trilha.\n\n## Leitura cruzada com fontes oficiais\n\n- [WorkWithPlus for Web - Toc](https://docs.workwithplus.com/web)\n- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/servlet/com.wiki.wwpbaseobjects.home)\n- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/web)\n\nAs fontes oficiais mostram que Dynamic Forms faz parte do conjunto de funcionalidades centrais do WorkWithPlus for Web, e nao de uma extensao improvisada do projeto.\n\n## Riscos e limites\n\n- Nao usar `Dynamic Forms` como desculpa para esconder modelagem ruim.\n- Nao misturar definicao, instancia e view numa unica rotina.\n- Nao tratar o wizard como um detalhe visual isolado.\n- Nao importar semantica de `k2b` para o fluxo de formularios dinamicos.\n\n## Uso pratico\n\nUse este capitulo quando a conversa for sobre formulario evolutivo, etapa de wizard, validacao dinamica, composicao de elemento ou persistencia de instancias. Se o formulario precisar \"nascer e crescer\" dentro do runtime, e aqui que a trilha responde.",
      "relacionados": [
        "README.md",
        "02-wwp-prompts-e-dynamic-forms.md",
        "03-workwiths-de-negocio-e-filtros.md",
        "05-apis-rest-e-integracoes.md",
        "07-base-objects-notificacoes-e-colaboracao.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/06-dynamic-forms-em-cenario-real.md"
    },
    {
      "id": "v09-wwp-base-objects-notificacoes-colaboracao",
      "titulo": "Base objects, notificacoes e colaboracao",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "notifications",
        "discussions",
        "subscriptions",
        "mail",
        "collaboration"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Base objects, notificacoes e colaboracao\n\n## Leitura executiva\n\nA camada de colaboracao de `ExternalProject` e robusta. Ela mistura notificacao web, discussao encadeada, subscriptions, email, SMS e objetos de contexto de `WWPBaseObjects`, tudo com nomes muito explicitos.\n\nEsse capitulo serve para ler o ecossistema como um sistema unico de colaboracao e alerta. O usuario nao recebe apenas mensagem; ele recebe contexto, visualizacao, opt-in e historico.\n\n## Evidencias ExternalProject\n\n- `WWPBaseObjects.Notifications.Common.WWP_NotificationDefinition`\n- `WWPBaseObjects.Notifications.Common.WWP_NotificationDefinition_BC`\n- `WWPBaseObjects.Notifications.Common.WWP_Notification`\n- `WWPBaseObjects.Notifications.Common.WWP_Notification_BC`\n- `WWPBaseObjects.Notifications.Web.WWP_WebNotification`\n- `WWPBaseObjects.Notifications.Web.WWP_WebNotification_BC`\n- `WWPBaseObjects.Notifications.Web.WWP_WebClient`\n- `WWPBaseObjects.Notifications.Web.WWP_WebClient_BC`\n- `WWPBaseObjects.Notifications.Common.WWP_SendPendingNotifications`\n- `WWPBaseObjects.Notifications.Common.WWP_ChangeNotificationStatus`\n- `WWPBaseObjects.Notifications.Common.WWP_VisualizeNotification`\n- `WWPBaseObjects.Notifications.Common.WWP_VisualizeAllNotifications`\n- `WWPBaseObjects.Notifications.Web.WWP_RegisterWebClient`\n- `WWPBaseObjects.Notifications.Web.WWP_IsReceivedWebNotification`\n- `WWPBaseObjects.Notifications.Web.WWP_SetWebNotificationReceived`\n- `WWPBaseObjects.Notifications.Web.WWP_UpdateWebNotificationStatus`\n- `WWPBaseObjects.Discussions.WWP_DiscussionsWC`\n- `WWPBaseObjects.Discussions.WWP_DiscussionsOneThreadWC`\n- `WWPBaseObjects.Discussions.WWP_DiscussionsOneThreadCollapsedWC`\n- `WWPBaseObjects.Discussions.WWP_CreateAndNotifyDiscussionMessage`\n- `WWPBaseObjects.Discussions.WWP_GetUsersForDiscussionMentions`\n- `WWPBaseObjects.Discussions.WWP_SubscribeLoggedUserToDiscussion`\n- `WWPBaseObjects.Discussions.WWP_SubscribeMentionedUsersToDiscussion`\n- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettings`\n- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettingsByRole`\n- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettingsByRoleWC`\n- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsSettingsWC`\n- `WWPBaseObjects.Subscriptions.WWP_SubscriptionsPanel`\n- `WWPBaseObjects.Subscriptions.WWP_Subscription`\n- `WWPBaseObjects.Subscriptions.WWP_UserUpdateSubscription`\n- `WWPBaseObjects.Subscriptions.WWP_UserSetSubscription`\n- `WWPBaseObjects.Subscriptions.WWP_RoleUpdateSubscription`\n- `WWPBaseObjects.Subscriptions.WWP_CheckUserIsNotUnsubscribed`\n- `WWPBaseObjects.Mail.WWP_MailTemplate`\n- `WWPBaseObjects.Mail.WWP_MailTemplate_BC`\n- `WWPBaseObjects.Mail.WWP_Mail`\n- `WWPBaseObjects.Mail.WWP_Mail_BC`\n- `WWPBaseObjects.Mail.WWP_SendMail`\n- `WWPBaseObjects.Mail.WWP_UpdateMailStatus`\n- `WWPBaseObjects.SMS.WWP_SMS`\n- `WWPBaseObjects.SMS.WWP_SMS_BC`\n- `WWPBaseObjects.SMS.WWP_SendSMS`\n- `WWPBaseObjects.LoadWWPContext`\n- `WWPBaseObjects.SetWWPContext`\n- `WWPBaseObjects.WWP_Logger`\n\nEssa lista deixa claro que `ExternalProject` usa o pacote WWP como infraestrutura de colaboracao e nao como enfeite de tela.\n\n## Como ler a stack\n\n`WWP_NotificationDefinition` e o catalogo do que pode ser disparado. `WWP_WebClient` e a representacao do cliente web. `WWP_WebNotification` e o objeto efetivo da entrega.\n\n`WWP_Discussions*` cobre as telas de discussao e o fluxo de mensagens com mencao. `WWP_Subscriptions*` controla opt-in e preferencia por role ou usuario.\n\n`WWP_Mail*` e `WWP_SMS*` so fazem sentido como canais de entrega, nunca como regua principal de negocio. O negocio vive em outro lugar; aqui mora o transporte e a experiencia de notificacao.\n\n`LoadWWPContext`, `SetWWPContext` e `WWP_Logger` fecham o ciclo operacional para que a colaboracao nao fique sem contexto nem sem trilha de diagnostico.\n\n## Receita de autoria\n\n1. Defina a notificacao ou a discussao como um evento de negocio.\n2. Selecione o canal de entrega correto: web, email, SMS ou discussoes.\n3. Modele a configuracao separadamente da emissao.\n4. Respeite `subscriptions` para nao enviar mensagem a quem nao quer receber.\n5. Registre contexto e log quando a entrega ou a visualizacao importarem para auditoria.\n\nO ganho da trilha WWP e justamente esse: o desenvolvedor nao precisa reinventar colaboracao, so encaixar o evento no ecossistema certo.\n\n## Leitura cruzada com fontes oficiais\n\n- [WorkWithPlus for Web - Toc](https://docs.workwithplus.com/web)\n- [WorkWithPlus Documentation Center](https://docs.workwithplus.com/servlet/com.wiki.wwpbaseobjects.home)\n- [Single Sign On in applications using GAM](https://wiki.genexus.com/commwiki/wiki?25385,Single+Sign+On+in+applications+using+GAM=)\n\nAs fontes oficiais do WorkWithPlus mostram notificacoes e discussions como modulos de primeira classe. A doc de GAM reforca que o contexto de autenticacao e sessao continua sendo base para qualquer camada colaborativa.\n\n## Riscos e limites\n\n- Nao use notificacao como substituto de fluxo de negocio.\n- Nao empurre discussao para objetos de menu ou de seguranca.\n- Nao trate subscription como opcao cosmetica.\n- Nao misture a colaboracao WWP com objetos de `k2b`.\n\n## Uso pratico\n\nUse este capitulo quando a tarefa falar de notificar usuario, registrar client web, acompanhar mensagem, mencionar alguem, disparar e-mail, SMS ou entender por que um alerta apareceu. Se a pergunta for \"como a KB conversa com o usuario e com o time?\", esta e a pagina de partida.",
      "relacionados": [
        "README.md",
        "04-menu-perfil-e-gam-no-stack-wwp.md",
        "05-apis-rest-e-integracoes.md",
        "06-dynamic-forms-em-cenario-real.md"
      ],
      "fontes_principais": [
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../referencias/genexus-k2b-wwp-gam-fontes.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/07-base-objects-notificacoes-e-colaboracao.md"
    },
    {
      "id": "v09-wwp-laboratorio-e-segregacao",
      "titulo": "Laboratorio WWP e segregacao",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "laboratorio",
        "wwp",
        "segregacao"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Laboratorio WWP e segregacao\n\n## Leitura executiva\n\nEste laboratorio existe para exercitar WorkWithPlus com isolamento real. A prova pratica deve acontecer apenas no stack `wwp`, com `WWPBaseObjects`, `Dynamic Forms`, `GAMWW*` e telas `WW` estudados como partes do mesmo ecossistema.\n\n## Cenarios de laboratorio\n\n1. Abra o laboratorio dedicado e confirme o tema `WorkWithPlusDS`.\n2. Valide uma tela `WW` de negocio como `PessoaWW` sem mexer na camada `WWPBaseObjects`.\n3. Exercite filtro e export em `SolicitacaoServicoWW`.\n4. Trace o fluxo de menu por `WWPBaseObjects.LoadMenu_GAMMenu` e `GAMWWAppMenus`.\n5. Valide um formulario dinamico com `WWP_Form` e `WWP_FormInstance`.\n6. Teste uma API protegida por `GAM`, como `WhatsAppAPI`, separando contrato e UI.\n7. Observe uma funcionalidade de notificacao ou discussions sem acoplar regra de negocio na infraestrutura.\n8. Feche o laboratorio registrando o que e objeto de negocio, o que e `WWPBaseObjects` e o que ainda e hipotese.\n\n## Receita de segregacao\n\n1. Trate `WorkWithPlus` e `GAM` como dependencias obrigatorias do laboratorio.\n2. Preserve a separacao entre objetos `WW` de negocio e infraestrutura `WWPBaseObjects`.\n3. Se o pedido exigir `K2BTools`, interrompa o laboratorio e volte para o selector.\n4. Registre toda prova pratica no laboratorio dedicado antes de considerar a tarefa pronta.\n\n## Riscos e limites\n\n- Nao use a instalacao `k2b` para validar esta trilha.\n- Nao use `K2BFSG` ou `K2BListAll*` como referencia nesta area.\n\n## Uso pratico\n\n- Use este capitulo quando o stack ja estiver confirmado como `wwp`.\n- Consulte o volume generic apenas para decidir o tipo de objeto quando a tarefa ainda estiver ambigua.",
      "relacionados": [
        "README.md",
        "01-wwp-authoring.md",
        "02-wwp-prompts-e-dynamic-forms.md",
        "04-menu-perfil-e-gam-no-stack-wwp.md",
        "06-dynamic-forms-em-cenario-real.md",
        "../v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md"
      ],
      "fontes_principais": [
        "README.md",
        "01-wwp-authoring.md",
        "02-wwp-prompts-e-dynamic-forms.md"
      ],
      "kb_exemplars": [],
      "tipo": "capitulo",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/08-laboratorio-wwp-e-segregacao.md"
    },
    {
      "id": "v09-trilha-workwithplus",
      "titulo": "Trilha WorkWithPlus",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "wwp",
        "externalproject",
        "autoria"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "portal",
      "texto": "# Volume 9 - Trilha WorkWithPlus\n\n## Leitura executiva\n\nEsta trilha traduz `ExternalProject` em um laboratorio de autoria `wwp`. O foco e usar `WorkWithPlusDS`, `WWPBaseObjects`, `DynamicForms`, `PessoaWW`, `SolicitacaoServicoWW` e os objetos `GAMWW*` como espinha de aprendizagem e validacao.\n\nAs evidencias locais mais fortes desta trilha estao consolidadas em `2026-04-08-externalproject-autoria-wwp.md` e `2026-04-08-externalproject-kb-authoring-dossie.md`, que devem ser lidos junto com este volume quando a duvida for de autoria real e nao apenas de referencia externa.\n\n## Regras da trilha\n\n- KB exemplar: `C:\\KBs\\ExternalProject`\n- Instalacao alvo: `C:\\Program Files (x86)\\GeneXus\\GeneXus18`\n- Laboratorio alvo: `artefatos/temporarios/laboratorios/gx18-wwp/`\n- Nunca aplicar esta receita na instalacao `k2b`\n\n## Capitulos\n\n1. [Autoria com WorkWithPlus](01-wwp-authoring.md)\n2. [Prompts, Dynamic Forms e menu GAM](02-wwp-prompts-e-dynamic-forms.md)\n3. [Work Withs de negocio e filtros](03-workwiths-de-negocio-e-filtros.md)\n4. [Menu, perfil e GAM no stack WWP](04-menu-perfil-e-gam-no-stack-wwp.md)\n5. [APIs REST e integracoes](05-apis-rest-e-integracoes.md)\n6. [Dynamic Forms em cenario real](06-dynamic-forms-em-cenario-real.md)\n7. [Base objects, notificacoes e colaboracao](07-base-objects-notificacoes-e-colaboracao.md)\n8. [Laboratorio WWP e segregacao](08-laboratorio-wwp-e-segregacao.md)\n\n## Uso pratico\n\n- Use este volume apenas quando o stack estiver confirmado como `wwp`.\n- Para comparar com K2B, volte ao selector em v07 em vez de misturar receitas.\n- Para trabalho de negocio, comece no capitulo 3.\n- Para menu e seguranca, use o capitulo 4.\n- Para integracoes, use o capitulo 5.\n- Para formularios dinamicos, use o capitulo 6.\n- Para notificacoes e colaboracao, use o capitulo 7.\n- Para prova pratica com segregacao, use o capitulo 8.",
      "relacionados": [
        "../v07-fundamentos-de-autoria/README.md",
        "01-wwp-authoring.md",
        "02-wwp-prompts-e-dynamic-forms.md",
        "03-workwiths-de-negocio-e-filtros.md",
        "04-menu-perfil-e-gam-no-stack-wwp.md",
        "05-apis-rest-e-integracoes.md",
        "06-dynamic-forms-em-cenario-real.md",
        "07-base-objects-notificacoes-e-colaboracao.md",
        "08-laboratorio-wwp-e-segregacao.md"
      ],
      "fontes_principais": [
        "../../referencias/genexus-k2b-wwp-gam-fontes.md",
        "../../analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../analises/2026-04-08-externalproject-kb-authoring-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "volume",
      "caminho": "documentacao/portal-genexus/v09-trilha-workwithplus/README.md"
    },
    {
      "id": "external-project-analise",
      "titulo": "ExternalProject KB Analysis",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "external-project",
        "analysis",
        "k2b",
        "hotspot"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# ExternalProject KB Analysis\n\n## Purpose\n\nCompress the ExternalProject-specific context that repeatedly matters during analysis, triage, and authoring discussions in this workspace.\n\n## When to use\n\nUse this skill when the KB or XPZ under discussion is ExternalProject and the answer benefits from the known project hotspots, framework slices, or vocabulary already mapped in the workspace.\n\n## Primary references\n\n- `documentacao/portal-genexus/v02-atlas-external-project/README.md`\n- `documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md`\n- `documentacao/analises/2026-04-07-external-project-kb-inspecao.md`\n- `documentacao/portal-genexus/v05-casos-guiados/README.md`\n\n## Workflow\n\n1. Start from the portal and the ExternalProject atlas before reopening raw source.\n2. Anchor the answer in the known hotspots such as `GenericLoadRoutine`, `K2BFSG.FastStartGAMMenu`, `K2BListAll*`, and `prAPIClienteEmpresaCRUD`.\n3. Separate K2B orchestration, WorkWithPlus surfaces, GAM access, and domain objects.\n4. Say when the current dossier is enough and when a fresh KB or XPZ check is still needed.\n\n## Guardrails\n\n- Treat ExternalProject as a `k2b` study case even when `WW*` objects appear.\n- Do not present stale dossier information as if it were freshly revalidated.\n- Keep source material read-only unless the task explicitly moves into XPZ generation.\n\n## Outputs\n\n- Project-specific orientation tied to ExternalProject evidence\n- Relevant hotspots, framework slices, and next files to inspect\n- Clear confidence statement when the evidence is partial\n\n## Handoff\n\n- Route to `external-project-kb-adapter` for the compact adapter view.\n- Route to `genexus-xpz-dadoscarga` for XPZ mutation around `GenericLoadRoutine`.\n- Route to `genexus-k2b-authoring` when the user moves from analysis to implementation guidance.",
      "relacionados": [
        "../genexus-kb-readonly/SKILL.md",
        "../external-project-kb-adapter/SKILL.md",
        "../genexus-framework-triage/SKILL.md",
        "../genexus-k2b-authoring/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v02-atlas-external-project/README.md",
        "../../documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md",
        "../../documentacao/analises/2026-04-07-external-project-kb-inspecao.md",
        "../../documentacao/portal-genexus/v05-casos-guiados/README.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/external-project-analise/SKILL.md",
      "skill_type": "analysis",
      "kb_scope": "external-project",
      "maturidade": "audited",
      "handoff_skills": [
        "genexus-kb-readonly",
        "external-project-kb-adapter",
        "genexus-framework-triage",
        "genexus-k2b-authoring"
      ]
    },
    {
      "id": "external-project-kb-adapter",
      "titulo": "ExternalProject KB Adapter",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "external-project",
        "adapter",
        "kb",
        "k2b"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# ExternalProject KB Adapter\n\n## Purpose\n\nAct as the shortest path from a generic GeneXus question to the most relevant ExternalProject evidence and companion skills.\n\n## When to use\n\nUse this skill when the KB is ExternalProject and you want fast routing to the right dossier, hotspot cluster, or project-specific analysis path.\n\n## Primary references\n\n- `documentacao/portal-genexus/v02-atlas-external-project/README.md`\n- `documentacao/portal-genexus/v05-casos-guiados/README.md`\n- `documentacao/portal-genexus/v06-referencias-e-apendices/README.md`\n- `documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md`\n\n## Workflow\n\n1. Confirm the source under discussion is ExternalProject.\n2. Point to the atlas, dossier, and hotspot objects that best match the request.\n3. Route menu and permission questions to the menu/security flow.\n4. Route authoring questions to the K2B authoring flow after the project context is anchored.\n\n## Guardrails\n\n- Keep ExternalProject guidance tied to the workspace evidence, not memory.\n- Do not route ExternalProject through WorkWithPlus-only recipes.\n- Keep the adapter focused on orientation, not full investigation.\n\n## Outputs\n\n- Starting point for ExternalProject-specific analysis\n- Hotspot list matched to the request\n- Recommended companion skill or utility\n\n## Handoff\n\n- Route to `genexus-menu-security` for visibility, permissions, startup, and GAM.\n- Route to `external-project-analise` for deeper project context.\n- Route to `genexus-k2b-authoring` for authoring guidance in the ExternalProject stack.",
      "relacionados": [
        "../genexus-kb-readonly/SKILL.md",
        "../genexus-framework-triage/SKILL.md",
        "../genexus-menu-security/SKILL.md",
        "../external-project-analise/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v02-atlas-external-project/README.md",
        "../../documentacao/portal-genexus/v05-casos-guiados/README.md",
        "../../documentacao/portal-genexus/v06-referencias-e-apendices/README.md",
        "../../documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/external-project-kb-adapter/SKILL.md",
      "skill_type": "adapter",
      "kb_scope": "external-project",
      "maturidade": "audited",
      "handoff_skills": [
        "genexus-kb-readonly",
        "genexus-framework-triage",
        "genexus-menu-security",
        "external-project-analise"
      ]
    },
    {
      "id": "externalproject-kb-adapter",
      "titulo": "ExternalProject KB Adapter",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "externalproject",
        "adapter",
        "wwp",
        "gam"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# ExternalProject KB Adapter\n\n## Purpose\n\nAct as the shortest path from a generic GeneXus question to the most relevant ExternalProject evidence and WorkWithPlus-specific anchors.\n\n## When to use\n\nUse this skill when the KB is ExternalProject and the answer benefits from concrete WWP exemplars, GAMWW objects, or Dynamic Forms anchors already mapped in the workspace.\n\n## Primary references\n\n- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md`\n- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`\n\n## Workflow\n\n1. Confirm the source under discussion is ExternalProject.\n2. Start from the ExternalProject anchors such as `PessoaWW`, `SolicitacaoServicoWW`, `WWPBaseObjects.LoadMenu_GAMMenu`, and `GAMWW*`.\n3. Route the request into the correct WWP skill once the dominant surface is clear.\n4. Keep outputs read-only when the KB is the source.\n\n## Guardrails\n\n- Do not reroute ExternalProject guidance through K2BTools.\n- Do not reuse the K2B installation or ExternalProject-specific menu objects.\n- Keep the adapter focused on orientation, not full implementation detail.\n\n## Outputs\n\n- ExternalProject-specific starting point\n- Relevant WWP anchors and next files to inspect\n- Recommended WWP companion skill\n\n## Handoff\n\n- Route to `genexus-wwp-authoring` for general WWP authoring.\n- Route to `genexus-wwp-prompts-and-dynamic-forms` for prompts and Dynamic Forms.",
      "relacionados": [
        "../genexus-kb-readonly/SKILL.md",
        "../genexus-wwp-authoring/SKILL.md",
        "../genexus-wwp-prompts-and-dynamic-forms/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md",
        "../../documentacao/analises/2026-04-08-externalproject-autoria-wwp.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/externalproject-kb-adapter/SKILL.md",
      "skill_type": "adapter",
      "kb_scope": "externalproject",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-kb-readonly",
        "genexus-wwp-authoring",
        "genexus-wwp-prompts-and-dynamic-forms"
      ]
    },
    {
      "id": "genexus-authoring-foundations",
      "titulo": "GeneXus Authoring Foundations",
      "stack_profile": "generic",
      "frameworks": [
        "genexus"
      ],
      "tags": [
        "authoring",
        "foundations",
        "generic",
        "workspace-contract"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Authoring Foundations\n\n## Purpose\n\nGive pattern-neutral guidance for choosing the right GeneXus object before any stack-specific recipe is introduced.\n\n## When to use\n\nUse this skill when the task is about object choice, authoring intent, or generic GeneXus creation flow and the stack is not fixed yet.\n\n## Primary references\n\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md`\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md`\n\n## Workflow\n\n1. Pair with `genexus-stack-selector` before giving practical steps.\n2. Choose between `Transaction`, `Procedure`, `Data Provider`, `SDT`, `API`, or screen.\n3. Keep the explanation generic until the stack is explicit.\n4. State the validation expectation before the answer is treated as reliable.\n\n## Guardrails\n\n- Do not leak K2B or WWP rules into the generic explanation.\n- Stop and reroute when the answer depends on a stack-owned pattern.\n\n## Outputs\n\n- Pattern-neutral object choice\n- Decision rationale\n- Validation path for the next step\n\n## Handoff\n\n- Route to `genexus-transaction-and-bc`, `genexus-procedure-and-api`, or `genexus-screen-authoring` based on object type.\n- Route to `genexus-k2b-authoring` or `genexus-wwp-authoring` once the stack is confirmed.",
      "relacionados": [
        "../genexus-stack-selector/SKILL.md",
        "../genexus-transaction-and-bc/SKILL.md",
        "../genexus-procedure-and-api/SKILL.md",
        "../genexus-validation-and-gxtest/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md",
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/01-stack-selector-e-perfis.md",
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-authoring-foundations/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "generic",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-stack-selector",
        "genexus-transaction-and-bc",
        "genexus-procedure-and-api",
        "genexus-validation-and-gxtest"
      ]
    },
    {
      "id": "genexus-data-provider-and-sdt",
      "titulo": "GeneXus Data Provider and SDT",
      "stack_profile": "generic",
      "frameworks": [
        "genexus"
      ],
      "tags": [
        "data-provider",
        "sdt",
        "load",
        "generic"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Data Provider and SDT\n\n## Purpose\n\nClarify when structured data generation belongs in `SDT + Data Provider` instead of a manual screen or pattern-owned surface.\n\n## When to use\n\nUse this skill when the task involves structured outputs, data loads, data contracts, or the line between administration UI and data generation is unclear.\n\n## Primary references\n\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md`\n- `documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md`\n\n## Workflow\n\n1. Decide whether the problem is structure, load, integration, or human interaction.\n2. Prefer `SDT + Data Provider` when the output is structured and repeatable.\n3. Keep UI concerns separate unless a screen is truly required.\n4. Route to `genexus-xpz-dadoscarga` when the real task is `GenericLoadRoutine`.\n\n## Guardrails\n\n- Do not turn a load problem into a UI problem by default.\n- Do not assume `GenericLoadRoutine` is a WorkWithPlus feature.\n\n## Outputs\n\n- Recommendation between Data Provider, SDT, and screen flow\n- Data-shape rationale\n- Next validation or implementation path\n\n## Handoff\n\n- Route to `genexus-screen-authoring` when the user needs a human-operated surface.\n- Route to `genexus-xpz-dadoscarga` for XPZ-backed load changes.",
      "relacionados": [
        "../genexus-authoring-foundations/SKILL.md",
        "../genexus-screen-authoring/SKILL.md",
        "../genexus-xpz-dadoscarga/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md",
        "../../documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-data-provider-and-sdt/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "generic",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-authoring-foundations",
        "genexus-screen-authoring",
        "genexus-xpz-dadoscarga"
      ]
    },
    {
      "id": "genexus-framework-triage",
      "titulo": "GeneXus Framework Triage",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "triage",
        "framework",
        "ownership",
        "workspace-contract"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Framework Triage\n\n## Purpose\n\nSeparate framework infrastructure from custom business logic so later guidance stays accurate and routes to the right stack.\n\n## When to use\n\nUse this skill when the main question is \"what owns this object or flow?\" and the answer depends on distinguishing GeneXus core, GAM, K2BTools, WorkWithPlus, or wrapped custom code.\n\n## Primary references\n\n- `documentacao/portal-genexus/README.md`\n- `documentacao/portal-genexus/v03-frameworks-e-padroes/README.md`\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`\n\n## Workflow\n\n1. Identify the object family, naming pattern, and nearest related objects.\n2. Check whether the object is generated, framework-owned, or business-owned.\n3. Classify the result as `framework-owned`, `business-owned`, `framework-wrapped business logic`, or `mixed/uncertain`.\n4. Explain the reason in plain language and anchor it in the KB or workspace evidence.\n5. If the stack becomes explicit, hand off to the matching stack skill instead of staying generic.\n\n## Guardrails\n\n- Do not classify by name alone when dependencies contradict the name.\n- Do not call a business object \"framework\" only because it lives near generated objects.\n- Keep mixed cases tentative and say what extra source would settle the decision.\n\n## Outputs\n\n- Object or flow classification\n- Evidence used for the classification\n- Why the classification matters for the next step\n- The next skill or validation path when the stack is proven\n\n## Handoff\n\n- Route to `genexus-menu-security` when the triage touches menus, roles, groups, startup, or visibility.\n- Route to `genexus-k2b-authoring` for confirmed `k2b` authoring guidance.\n- Route to `genexus-wwp-authoring` for confirmed `wwp` authoring guidance.",
      "relacionados": [
        "../genexus-kb-readonly/SKILL.md",
        "../genexus-menu-security/SKILL.md",
        "../genexus-stack-selector/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/README.md",
        "../../documentacao/portal-genexus/v03-frameworks-e-padroes/README.md",
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-framework-triage/SKILL.md",
      "skill_type": "triage",
      "kb_scope": "generic",
      "maturidade": "audited",
      "handoff_skills": [
        "genexus-kb-readonly",
        "genexus-menu-security",
        "genexus-stack-selector"
      ]
    },
    {
      "id": "genexus-k2b-authoring",
      "titulo": "GeneXus K2B Authoring",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "k2b",
        "authoring",
        "external-project",
        "patterns"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus K2B Authoring\n\n## Purpose\n\nProvide K2B-specific authoring guidance while keeping generated surfaces, safe extension points, and validation paths clearly separated.\n\n## When to use\n\nUse this skill when the stack is confirmed as `k2b` and the user needs practical authoring guidance for K2BTools-owned flows.\n\n## Primary references\n\n- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`\n- `documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md`\n- `documentacao/analises/2026-04-08-external-project-autoria-k2b.md`\n- `documentacao/analises/2026-04-08-matriz-confianca-k2b.md`\n\n## Workflow\n\n1. Confirm the stack is `k2b`.\n2. Anchor the answer in ExternalProject exemplars when a concrete example helps.\n3. Separate data model, business logic, and pattern-owned UI.\n4. Call out what is safe to extend versus what is generated.\n5. State the K2B validation path.\n\n## Guardrails\n\n- Never recommend the WWP installation for this stack.\n- Never treat `K2BFSG` or `K2BListAll*` as generic GeneXus objects.\n- Never reuse a WorkWithPlus recipe in this flow.\n\n## Outputs\n\n- K2B-specific authoring recommendation\n- Safe extension boundary\n- Validation path and confidence statement\n\n## Handoff\n\n- Route to `genexus-k2b-menu-and-security` when the request is about startup, visibility, or permissions.\n- Route to `genexus-validation-and-gxtest` for the lab and verification path.",
      "relacionados": [
        "../genexus-stack-selector/SKILL.md",
        "../external-project-kb-adapter/SKILL.md",
        "../genexus-k2b-menu-and-security/SKILL.md",
        "../genexus-validation-and-gxtest/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v08-trilha-k2btools/README.md",
        "../../documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md",
        "../../documentacao/analises/2026-04-08-external-project-autoria-k2b.md",
        "../../documentacao/analises/2026-04-08-matriz-confianca-k2b.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-k2b-authoring/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "external-project",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-stack-selector",
        "external-project-kb-adapter",
        "genexus-k2b-menu-and-security",
        "genexus-validation-and-gxtest"
      ]
    },
    {
      "id": "genexus-k2b-menu-and-security",
      "titulo": "GeneXus K2B Menu and Security",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "k2b",
        "menu",
        "security",
        "authoring"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus K2B Menu and Security\n\n## Purpose\n\nTranslate menu, startup, GAM, and visibility questions into K2B-specific authoring guidance instead of generic analysis only.\n\n## When to use\n\nUse this skill when the stack is `k2b` and the task is about menu construction, startup objects, permissions, or visibility behavior.\n\n## Primary references\n\n- `documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md`\n- `documentacao/portal-genexus/v05-casos-guiados/01-menu-permissoes.md`\n- `documentacao/portal-genexus/v02-atlas-external-project/02-menu-seguranca-gam.md`\n\n## Workflow\n\n1. Confirm the stack is `k2b`.\n2. Map startup objects, menu objects, and GAM sources together.\n3. Explain visibility, permission, and reachability as different layers.\n4. Use ExternalProject exemplars when you need a concrete path.\n\n## Guardrails\n\n- Do not route this guidance through WorkWithPlus menu helpers.\n- Do not assume hidden means blocked.\n- Keep pattern-owned menu infrastructure separate from business authorization rules.\n\n## Outputs\n\n- K2B menu/security authoring recommendation\n- Objects and layers involved\n- Validation path for the K2B lab\n\n## Handoff\n\n- Route to `genexus-menu-security` for read-only investigation first when the source of truth is still unclear.\n- Route to `genexus-validation-and-gxtest` before claiming the flow is verified.",
      "relacionados": [
        "../genexus-menu-security/SKILL.md",
        "../external-project-kb-adapter/SKILL.md",
        "../genexus-validation-and-gxtest/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md",
        "../../documentacao/portal-genexus/v05-casos-guiados/01-menu-permissoes.md",
        "../../documentacao/portal-genexus/v02-atlas-external-project/02-menu-seguranca-gam.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-k2b-menu-and-security/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "external-project",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-menu-security",
        "external-project-kb-adapter",
        "genexus-validation-and-gxtest"
      ]
    },
    {
      "id": "genexus-kb-readonly",
      "titulo": "GeneXus KB Read-Only Analysis",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "kb-readonly",
        "analysis",
        "xpz",
        "workspace-contract"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus KB Read-Only Analysis\n\n## Purpose\n\nProvide a safe, repeatable workflow for reading KBs, XPZs, and generated artifacts without writing into the source directories.\n\n## When to use\n\nUse this skill when the task is to understand, explain, inspect, or triage a KB, XPZ, or export while keeping the source material read-only.\n\n## Primary references\n\n- `documentacao/portal-genexus/README.md`\n- `documentacao/portal-genexus/v01-fundamentos/README.md`\n- `documentacao/guias/genexus-kb-readonly-playbook.md`\n- `utilitarios/inspect_genexus_kb.py`\n- `utilitarios/search_nav_objects.py`\n\n## Workflow\n\n1. Treat the KB or XPZ as read-only input from the first step.\n2. Start with the portal and the closest workspace dossier before reopening source material.\n3. Use `inspect_genexus_kb.py` for a KB overview and `search_nav_objects.py` for targeted lookups.\n4. Separate framework signals from business signals before explaining ownership.\n5. Route to a project adapter or stack skill when the request becomes project-specific or authoring-specific.\n\n## Guardrails\n\n- Never write into `C:\\KBs\\ExternalProject` or `C:\\KBs\\ExternalProject`.\n- Do not present inferred behavior as confirmed KB evidence.\n- Keep outputs in the workspace only.\n\n## Outputs\n\n- Read-only summary anchored in workspace evidence\n- Object and framework slices involved\n- Gaps or uncertainties that still require source verification\n- The next skill or utility to use if the request narrows\n\n## Handoff\n\n- Route to `genexus-framework-triage` for ownership classification.\n- Route to `genexus-menu-security` when access or menus are central.\n- Route to `external-project-kb-adapter` or `externalproject-kb-adapter` when the KB is known.",
      "relacionados": [
        "../genexus-framework-triage/SKILL.md",
        "../genexus-menu-security/SKILL.md",
        "../external-project-kb-adapter/SKILL.md",
        "../externalproject-kb-adapter/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/README.md",
        "../../documentacao/portal-genexus/v01-fundamentos/README.md",
        "../../documentacao/guias/genexus-kb-readonly-playbook.md",
        "../../utilitarios/inspect_genexus_kb.py",
        "../../utilitarios/search_nav_objects.py"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-kb-readonly/SKILL.md",
      "skill_type": "analysis",
      "kb_scope": "generic",
      "maturidade": "audited",
      "handoff_skills": [
        "genexus-framework-triage",
        "genexus-menu-security",
        "external-project-kb-adapter",
        "externalproject-kb-adapter"
      ]
    },
    {
      "id": "genexus-menu-security",
      "titulo": "GeneXus Menu and Security Analysis",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "menu",
        "security",
        "gam",
        "k2b"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Menu and Security Analysis\n\n## Purpose\n\nExplain startup wiring, menu construction, visibility, and access control without mixing UI reachability with permission truth.\n\n## When to use\n\nUse this skill when the request is about menus, startup, roles, groups, permissions, GAM, or visible versus hidden functionality in the current workspace.\n\n## Primary references\n\n- `documentacao/portal-genexus/v05-casos-guiados/README.md`\n- `documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md`\n- `documentacao/portal-genexus/v02-atlas-external-project/02-menu-seguranca-gam.md`\n- `documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md`\n\n## Workflow\n\n1. Map the startup chain, menu builders, and GAM sources together.\n2. Separate visibility, permission, and reachability as different concerns.\n3. Inspect `GenericLoadRoutine`, `K2BFSG.FastStartGAMMenu`, `K2BListAllStaticMenus`, and `K2BListAllMenusInitializations` as one cluster when applicable.\n4. Summarize where the real blocker lives: menu wiring, role/group assignment, or startup configuration.\n\n## Guardrails\n\n- Do not assume hidden means blocked.\n- Do not explain K2B startup behavior through WorkWithPlus menu helpers.\n- Keep the analysis read-only unless the user explicitly asks for XPZ mutation.\n\n## Outputs\n\n- Access map for the affected flow\n- Menu and security objects involved\n- Mismatch or risk detected\n- Recommended next verification step\n\n## Handoff\n\n- Route to `external-project-kb-adapter` for project-specific context.\n- Route to `genexus-k2b-menu-and-security` when the user wants authoring guidance instead of analysis.\n- Route to `genexus-xpz-dadoscarga` when permissions must be changed through `GenericLoadRoutine`.",
      "relacionados": [
        "../genexus-kb-readonly/SKILL.md",
        "../genexus-framework-triage/SKILL.md",
        "../external-project-kb-adapter/SKILL.md",
        "../genexus-k2b-menu-and-security/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v05-casos-guiados/README.md",
        "../../documentacao/portal-genexus/v08-trilha-k2btools/02-k2b-menu-e-security.md",
        "../../documentacao/portal-genexus/v02-atlas-external-project/02-menu-seguranca-gam.md",
        "../../documentacao/analises/2026-04-07-external-project-kb-readonly-dossie.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-menu-security/SKILL.md",
      "skill_type": "analysis",
      "kb_scope": "external-project",
      "maturidade": "audited",
      "handoff_skills": [
        "genexus-kb-readonly",
        "genexus-framework-triage",
        "external-project-kb-adapter",
        "genexus-k2b-menu-and-security"
      ]
    },
    {
      "id": "genexus-procedure-and-api",
      "titulo": "GeneXus Procedure and API",
      "stack_profile": "generic",
      "frameworks": [
        "genexus"
      ],
      "tags": [
        "procedure",
        "api",
        "integration",
        "generic"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Procedure and API\n\n## Purpose\n\nKeep orchestration, business rules, and service contracts separate from UI and pattern-owned surfaces.\n\n## When to use\n\nUse this skill when the object in question is a procedure, integration routine, service API, or orchestration flow.\n\n## Primary references\n\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/03-procedures-e-apis.md`\n- `documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/05-apis-rest-e-integracoes.md`\n\n## Workflow\n\n1. Classify the object as batch, business rule, orchestration, or external API.\n2. Keep data contracts separate from UI behavior.\n3. Use BCs and SDTs when persistence or structured payloads must be explicit.\n4. Anchor the answer in a project exemplar when a real KB is available.\n\n## Guardrails\n\n- Do not confuse a pattern helper procedure with business orchestration.\n- Do not tie the API contract to a screen-specific implementation.\n\n## Outputs\n\n- Procedure or API shape recommendation\n- Contract and orchestration boundaries\n- Validation path for the chosen flow\n\n## Handoff\n\n- Route to `genexus-transaction-and-bc` when persistence semantics become central.\n- Route to `genexus-validation-and-gxtest` when the answer needs a verification plan.",
      "relacionados": [
        "../genexus-authoring-foundations/SKILL.md",
        "../genexus-transaction-and-bc/SKILL.md",
        "../genexus-validation-and-gxtest/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/03-procedures-e-apis.md",
        "../../documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/05-apis-rest-e-integracoes.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-procedure-and-api/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "generic",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-authoring-foundations",
        "genexus-transaction-and-bc",
        "genexus-validation-and-gxtest"
      ]
    },
    {
      "id": "genexus-screen-authoring",
      "titulo": "GeneXus Screen Authoring",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "screen",
        "web-panel",
        "ui",
        "generic"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Screen Authoring\n\n## Purpose\n\nClarify whether a requested surface should stay a generic GeneXus screen or be routed into a stack-owned pattern surface.\n\n## When to use\n\nUse this skill when the request is about screens, prompts, web panels, work with surfaces, or the tradeoff between custom UI and pattern-owned UI.\n\n## Primary references\n\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md`\n- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`\n\n## Workflow\n\n1. Decide whether the surface is custom, K2B-owned, or WWP-owned.\n2. Keep the generic explanation limited to GeneXus screen semantics.\n3. Route to the stack-specific skill as soon as the owning pattern is known.\n4. State what part of the screen is custom versus generated.\n\n## Guardrails\n\n- Never mix K2B and WWP screen patterns in the same answer.\n- Do not stay generic longer than needed once the stack is proven.\n\n## Outputs\n\n- Screen ownership recommendation\n- Safe customization boundary\n- Next stack-specific handoff when needed\n\n## Handoff\n\n- Route to `genexus-k2b-authoring` for K2B surfaces.\n- Route to `genexus-wwp-authoring` or `genexus-wwp-prompts-and-dynamic-forms` for WWP surfaces.",
      "relacionados": [
        "../genexus-stack-selector/SKILL.md",
        "../genexus-k2b-authoring/SKILL.md",
        "../genexus-wwp-authoring/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/04-data-providers-sdts-e-telas.md",
        "../../documentacao/portal-genexus/v08-trilha-k2btools/README.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-screen-authoring/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "generic",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-stack-selector",
        "genexus-k2b-authoring",
        "genexus-wwp-authoring"
      ]
    },
    {
      "id": "genexus-stack-selector",
      "titulo": "GeneXus Stack Selector",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "stack",
        "selector",
        "orchestration",
        "routing"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Stack Selector\n\n## Purpose\n\nForce an explicit stack decision before authoring guidance starts so generic, K2B, and WWP rules do not leak into each other.\n\n## When to use\n\nUse this skill whenever a GeneXus authoring request has not yet been locked to `generic`, `k2b`, or `wwp`.\n\n## Primary references\n\n- `documentacao/portal-genexus/README.md`\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md`\n- `documentacao/portal-genexus/v08-trilha-k2btools/README.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`\n- `utilitarios/catalogar_objetos_autoria.py`\n\n## Workflow\n\n1. Confirm whether the request is `generic`, `k2b`, or `wwp`.\n2. If a KB is available, use `catalogar_objetos_autoria.py` to confirm the stack signals.\n3. Reject mixed-stack guidance and reroute if the requested stack conflicts with the KB.\n4. Read the matching portal volume before offering practical steps.\n\n## Guardrails\n\n- Pick one stack before giving any recipe.\n- Route `ExternalProject` to `k2b` and `ExternalProject` to `wwp`.\n- Refuse mixed-stack guidance.\n\n## Outputs\n\n- Selected stack\n- Matching KB and lab\n- What must not be mixed with that stack\n\n## Handoff\n\n- Route to `genexus-authoring-foundations` for generic authoring.\n- Route to `genexus-k2b-authoring` for K2B.\n- Route to `genexus-wwp-authoring` for WWP.",
      "relacionados": [
        "../genexus-authoring-foundations/SKILL.md",
        "../genexus-k2b-authoring/SKILL.md",
        "../genexus-wwp-authoring/SKILL.md",
        "../externalproject-kb-adapter/SKILL.md",
        "../external-project-kb-adapter/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/README.md",
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/README.md",
        "../../documentacao/portal-genexus/v08-trilha-k2btools/README.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md",
        "../../utilitarios/catalogar_objetos_autoria.py"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-stack-selector/SKILL.md",
      "skill_type": "orchestration",
      "kb_scope": "generic",
      "maturidade": "audited",
      "handoff_skills": [
        "genexus-authoring-foundations",
        "genexus-k2b-authoring",
        "genexus-wwp-authoring",
        "externalproject-kb-adapter",
        "external-project-kb-adapter"
      ]
    },
    {
      "id": "genexus-transaction-and-bc",
      "titulo": "GeneXus Transaction and BC",
      "stack_profile": "generic",
      "frameworks": [
        "genexus"
      ],
      "tags": [
        "transaction",
        "business-component",
        "persistence",
        "generic"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Transaction and BC\n\n## Purpose\n\nExplain how data modeling, `Transaction`, and `Business Component=True` fit together before stack-owned UI patterns enter the picture.\n\n## When to use\n\nUse this skill when the question is about persistence, transactions, BC usage, or the boundary between model and UI.\n\n## Primary references\n\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/02-transactions-e-bc.md`\n- `documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`\n\n## Workflow\n\n1. Explain the role of the `Transaction`.\n2. Explain when `Business Component=True` is required.\n3. Separate data model, BC usage, and pattern-owned UI.\n4. Route to a stack skill only when the surface pattern matters.\n\n## Guardrails\n\n- Do not present generated UI details as BC semantics.\n- Keep persistence rules separate from menu and security concerns.\n\n## Outputs\n\n- Transaction and BC recommendation\n- Persistence boundary\n- Validation path for the chosen pattern\n\n## Handoff\n\n- Route to `genexus-procedure-and-api` when the BC feeds procedures or APIs.\n- Route to `genexus-validation-and-gxtest` before claiming the behavior is verified.",
      "relacionados": [
        "../genexus-authoring-foundations/SKILL.md",
        "../genexus-procedure-and-api/SKILL.md",
        "../genexus-validation-and-gxtest/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/02-transactions-e-bc.md",
        "../../documentacao/portal-genexus/v08-trilha-k2btools/01-k2b-authoring.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-transaction-and-bc/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "generic",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-authoring-foundations",
        "genexus-procedure-and-api",
        "genexus-validation-and-gxtest"
      ]
    },
    {
      "id": "genexus-validation-and-gxtest",
      "titulo": "GeneXus Validation and GXtest",
      "stack_profile": "generic",
      "frameworks": [
        "genexus",
        "k2btools",
        "workwithplus"
      ],
      "tags": [
        "validation",
        "gxtest",
        "lab",
        "confidence"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus Validation and GXtest\n\n## Purpose\n\nMake every authoring answer carry an explicit lab, validation mode, and confidence statement instead of implied certainty.\n\n## When to use\n\nUse this skill when the answer needs verification guidance, lab setup, GXtest direction, or a concrete confidence level.\n\n## Primary references\n\n- `documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md`\n- `documentacao/portal-genexus/v06-referencias-e-apendices/01-catalogo-fontes.md`\n- `utilitarios/verificar_perfis_genexus.py`\n\n## Workflow\n\n1. Confirm the installation and lab for the selected stack.\n2. State the validation mode: KB evidence, lab smoke check, manual checklist, or GXtest.\n3. State the confidence level explicitly.\n4. Refuse to validate `k2b` work on the `wwp` installation or the reverse.\n\n## Guardrails\n\n- No completion claim without a concrete validation mode.\n- No stack-agnostic lab instructions.\n\n## Outputs\n\n- Validation path\n- Matching lab and installation\n- Confidence statement\n\n## Handoff\n\n- Route back to the selected stack skill once the validation path is fixed.\n- Route to `genexus-stack-selector` if the stack is still ambiguous.",
      "relacionados": [
        "../genexus-stack-selector/SKILL.md",
        "../genexus-k2b-authoring/SKILL.md",
        "../genexus-wwp-authoring/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v07-fundamentos-de-autoria/05-validacao-build-e-gxtest.md",
        "../../documentacao/portal-genexus/v06-referencias-e-apendices/01-catalogo-fontes.md",
        "../../utilitarios/verificar_perfis_genexus.py"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-validation-and-gxtest/SKILL.md",
      "skill_type": "validation",
      "kb_scope": "generic",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-stack-selector",
        "genexus-k2b-authoring",
        "genexus-wwp-authoring"
      ]
    },
    {
      "id": "genexus-wwp-authoring",
      "titulo": "GeneXus WorkWithPlus Authoring",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "wwp",
        "authoring",
        "externalproject",
        "dynamic-forms"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus WorkWithPlus Authoring\n\n## Purpose\n\nProvide WorkWithPlus-specific authoring guidance while keeping WWP infrastructure, business objects, and validation paths clearly separated.\n\n## When to use\n\nUse this skill when the stack is confirmed as `wwp` and the user needs practical authoring guidance for WorkWithPlus-owned surfaces.\n\n## Primary references\n\n- `documentacao/portal-genexus/v09-trilha-workwithplus/README.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md`\n- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`\n- `documentacao/analises/2026-04-08-matriz-confianca-wwp.md`\n\n## Workflow\n\n1. Confirm the stack is `wwp`.\n2. Distinguish custom business objects from `WWPBaseObjects` infrastructure.\n3. Use ExternalProject exemplars such as `PessoaWW` and `SolicitacaoServicoWW`.\n4. Tie the answer to the WWP installation and lab.\n5. State the confidence level and validation path.\n\n## Guardrails\n\n- Never mix K2B-specific menu or security objects into a WWP recipe.\n- Keep WorkWithPlus-specific guidance out of generic explanations unless the stack is confirmed.\n- Never reuse the K2B installation or Aries-based heuristics here.\n\n## Outputs\n\n- WWP-specific authoring recommendation\n- Infrastructure versus business boundary\n- WWP validation path\n\n## Handoff\n\n- Route to `genexus-wwp-prompts-and-dynamic-forms` when prompts or Dynamic Forms become central.\n- Route to `genexus-validation-and-gxtest` before claiming the flow is verified.",
      "relacionados": [
        "../genexus-stack-selector/SKILL.md",
        "../externalproject-kb-adapter/SKILL.md",
        "../genexus-wwp-prompts-and-dynamic-forms/SKILL.md",
        "../genexus-validation-and-gxtest/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/README.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/01-wwp-authoring.md",
        "../../documentacao/analises/2026-04-08-externalproject-autoria-wwp.md",
        "../../documentacao/analises/2026-04-08-matriz-confianca-wwp.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-wwp-authoring/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "externalproject",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-stack-selector",
        "externalproject-kb-adapter",
        "genexus-wwp-prompts-and-dynamic-forms",
        "genexus-validation-and-gxtest"
      ]
    },
    {
      "id": "genexus-wwp-prompts-and-dynamic-forms",
      "titulo": "GeneXus WWP Prompts and Dynamic Forms",
      "stack_profile": "wwp",
      "frameworks": [
        "genexus",
        "gam",
        "workwithplus"
      ],
      "tags": [
        "wwp",
        "dynamic-forms",
        "prompt",
        "externalproject"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus WWP Prompts and Dynamic Forms\n\n## Purpose\n\nHandle the WWP-specific layer where prompts, filters, menu wiring, and Dynamic Forms stop being generic screen guidance and become framework-owned behavior.\n\n## When to use\n\nUse this skill when the stack is `wwp` and the request is about prompts, filters, Dynamic Forms, or GAM-linked WWP menu behavior.\n\n## Primary references\n\n- `documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md`\n- `documentacao/portal-genexus/v09-trilha-workwithplus/06-dynamic-forms-em-cenario-real.md`\n- `documentacao/analises/2026-04-08-externalproject-autoria-wwp.md`\n\n## Workflow\n\n1. Confirm the stack is `wwp`.\n2. Distinguish business screens from `WWPBaseObjects` and `DynamicForms` infrastructure.\n3. Anchor the answer in ExternalProject exemplars such as `WWPBaseObjects.LoadMenu_GAMMenu` and `WorkWithPlus.DynamicForms.*`.\n4. State the WWP lab validation path and the confidence level.\n\n## Guardrails\n\n- Do not explain Dynamic Forms using K2B semantics.\n- Do not recommend the K2B installation for this work.\n- Do not map `GAMWW*` back to K2B menu loaders.\n\n## Outputs\n\n- Prompt or Dynamic Forms recommendation\n- WWP object anchors to inspect\n- Validation path in the WWP lab\n\n## Handoff\n\n- Route to `externalproject-kb-adapter` for project-specific anchors.\n- Route to `genexus-validation-and-gxtest` for the verification path.",
      "relacionados": [
        "../genexus-wwp-authoring/SKILL.md",
        "../externalproject-kb-adapter/SKILL.md",
        "../genexus-validation-and-gxtest/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/02-wwp-prompts-e-dynamic-forms.md",
        "../../documentacao/portal-genexus/v09-trilha-workwithplus/06-dynamic-forms-em-cenario-real.md",
        "../../documentacao/analises/2026-04-08-externalproject-autoria-wwp.md"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-wwp-prompts-and-dynamic-forms/SKILL.md",
      "skill_type": "authoring",
      "kb_scope": "externalproject",
      "maturidade": "operational",
      "handoff_skills": [
        "genexus-wwp-authoring",
        "externalproject-kb-adapter",
        "genexus-validation-and-gxtest"
      ]
    },
    {
      "id": "genexus-xpz-dadoscarga",
      "titulo": "GeneXus XPZ and GenericLoadRoutine",
      "stack_profile": "k2b",
      "frameworks": [
        "genexus",
        "gam",
        "k2btools"
      ],
      "tags": [
        "xpz",
        "dadoscarga",
        "csv",
        "permissions"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "skill",
      "texto": "# GeneXus XPZ and GenericLoadRoutine\n\n## Purpose\n\nProvide the safe path for inspecting or updating `GenericLoadRoutine` through XPZ artifacts without overwriting the original export.\n\n## When to use\n\nUse this skill when the target is a `.xpz`, especially `GenericLoadRoutine`, and the request involves inspection, source extraction, or permission filling from CSV.\n\n## Primary references\n\n- `documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md`\n- `utilitarios/inspect_xpz.py`\n- `utilitarios/edit_xpz.py`\n- `utilitarios/fill_dadoscarga_from_csv.py`\n- `utilitarios/fill_dadoscarga_admin_group_from_csv.py`\n\n## Workflow\n\n1. Inspect the XPZ before editing and confirm the target object.\n2. Preserve the original XPZ and always write a new output artifact unless the user explicitly asks otherwise.\n3. Prefer the canonical scripts in `utilitarios/` over manual XML edits.\n4. Re-open the generated XPZ and validate the requested section after every change.\n\n## Guardrails\n\n- Treat the input XPZ as read-only source material.\n- Do not overwrite the source export by default.\n- Keep edits limited to the requested section, especially under `Grupos -> Item(Administrador) -> Permissoes`.\n\n## Outputs\n\n- Inspection summary or updated output XPZ\n- Validation report with accepted, skipped, and final permission counts\n- Clear statement of what changed and what stayed untouched\n\n## Handoff\n\n- Route to `genexus-menu-security` when the request is really about access semantics rather than XPZ mechanics.\n- Route to `external-project-kb-adapter` when the user needs ExternalProject context around the updated permissions.",
      "relacionados": [
        "../genexus-kb-readonly/SKILL.md",
        "../genexus-menu-security/SKILL.md",
        "../external-project-kb-adapter/SKILL.md"
      ],
      "fontes_principais": [
        "../../documentacao/portal-genexus/v05-casos-guiados/04-apis-dadoscarga.md",
        "../../utilitarios/inspect_xpz.py",
        "../../utilitarios/edit_xpz.py",
        "../../utilitarios/fill_dadoscarga_from_csv.py",
        "../../utilitarios/fill_dadoscarga_admin_group_from_csv.py"
      ],
      "kb_exemplars": [],
      "tipo": "skill",
      "caminho": "habilidades-em-preparacao/genexus-xpz-dadoscarga/SKILL.md",
      "skill_type": "adapter",
      "kb_scope": "xpz",
      "maturidade": "audited",
      "handoff_skills": [
        "genexus-kb-readonly",
        "genexus-menu-security",
        "external-project-kb-adapter"
      ]
    },
    {
      "id": "matriz-confianca-generic",
      "titulo": "Matriz de confianca generic",
      "stack_profile": "generic",
      "frameworks": [],
      "tags": [
        "matriz-confianca",
        "generic"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "matrix",
      "texto": "{\n  \"stack_profile\": \"generic\",\n  \"topics\": [\n    {\n      \"topic_id\": \"transaction-and-bc\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?2277%2CBusiness+Component+variables+methods=\",\n        \"https://wiki.genexus.com/commwiki/wiki?31696%2CBusiness+Component+Update+method=\",\n        \"https://wiki.genexus.com/commwiki/wiki?8546%2CFunctions+in+Transactions=\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"procedure-and-api\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?28213,Procedures+Category\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"data-provider-and-sdt\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?56081%2CData+Provider+property+in+Attributes%2FVariables=\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"screen-authoring\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?15974,Web+Panel+object\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+manual-checklist\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"validation-and-gxtest\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?46652,GXtest+Category\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"lab+gxtest\",\n      \"status\": \"weak_signal\"\n    }\n  ],\n  \"coverage_summary\": {\n    \"topic_count\": 5,\n    \"official_topic_count\": 5,\n    \"vendor_topic_count\": 0,\n    \"community_topic_count\": 5\n  },\n  \"missing_evidence\": [\n    \"transaction-and-bc\",\n    \"procedure-and-api\",\n    \"data-provider-and-sdt\",\n    \"validation-and-gxtest\"\n  ],\n  \"gap_details\": [\n    {\n      \"topic_id\": \"transaction-and-bc\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"procedure-and-api\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"data-provider-and-sdt\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"validation-and-gxtest\",\n      \"motivo\": \"o tema depende de automacao de validacao mais forte do que a leitura estrutural da KB\",\n      \"evidencia_que_falta\": \"suite GXtest ou equivalente comprovando o fluxo de validacao\",\n      \"criterio_de_saida\": \"adicionar prova automatizada recorrente e promover o topico para confirmed\"\n    }\n  ],\n  \"warnings\": []\n}",
      "relacionados": [],
      "fontes_principais": [],
      "kb_exemplars": [],
      "tipo": "matrix",
      "caminho": "<generated>"
    },
    {
      "id": "matriz-confianca-k2b",
      "titulo": "Matriz de confianca k2b",
      "stack_profile": "k2b",
      "frameworks": [],
      "tags": [
        "matriz-confianca",
        "k2b"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "matrix",
      "texto": "{\n  \"stack_profile\": \"k2b\",\n  \"topics\": [\n    {\n      \"topic_id\": \"transaction-and-bc\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?2277%2CBusiness+Component+variables+methods=\",\n        \"https://wiki.genexus.com/commwiki/wiki?31696%2CBusiness+Component+Update+method=\",\n        \"https://wiki.genexus.com/commwiki/wiki?8546%2CFunctions+in+Transactions=\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"procedure-and-api\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?28213,Procedures+Category\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"data-provider-and-sdt\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?56081%2CData+Provider+property+in+Attributes%2FVariables=\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"screen-authoring\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?15974,Web+Panel+object\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+manual-checklist\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"validation-and-gxtest\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?46652,GXtest+Category\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"lab+gxtest\",\n      \"status\": \"weak_signal\"\n    },\n    {\n      \"topic_id\": \"k2b-pattern-lifecycle\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?8546%2CFunctions+in+Transactions=\"\n      ],\n      \"vendor_practice_sources\": [\n        \"https://wiki.k2btools.com/k2btools/wiki?21467%2CK2BTools+patterns=\",\n        \"https://wiki.k2btools.com/k2btools/wiki?20836%2CShow+Preview+action+in+K2BTools+patterns=\"\n      ],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [\n        \"ExternalProject: K2BFSG.FastStartGAMMenu\",\n        \"ExternalProject: WWPedido\"\n      ],\n      \"validation_mode\": \"kb+lab-k2b\",\n      \"status\": \"confirmed\"\n    },\n    {\n      \"topic_id\": \"k2b-menu-and-security\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=\"\n      ],\n      \"vendor_practice_sources\": [\n        \"https://wiki.k2btools.com/k2btools/wiki?22151%2CCreating+an+Entity+Services+instance=\"\n      ],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [\n        \"ExternalProject: K2BListAllMenusInitializations\",\n        \"ExternalProject: K2BListAllStaticMenus\",\n        \"ExternalProject: K2BFSG.FastStartGAMMenu\"\n      ],\n      \"validation_mode\": \"kb+lab-k2b\",\n      \"status\": \"confirmed\"\n    }\n  ],\n  \"coverage_summary\": {\n    \"topic_count\": 7,\n    \"official_topic_count\": 7,\n    \"vendor_topic_count\": 2,\n    \"community_topic_count\": 7\n  },\n  \"missing_evidence\": [\n    \"transaction-and-bc\",\n    \"procedure-and-api\",\n    \"data-provider-and-sdt\",\n    \"validation-and-gxtest\"\n  ],\n  \"gap_details\": [\n    {\n      \"topic_id\": \"transaction-and-bc\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"procedure-and-api\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"data-provider-and-sdt\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"validation-and-gxtest\",\n      \"motivo\": \"o tema depende de automacao de validacao mais forte do que a leitura estrutural da KB\",\n      \"evidencia_que_falta\": \"suite GXtest ou equivalente comprovando o fluxo de validacao\",\n      \"criterio_de_saida\": \"adicionar prova automatizada recorrente e promover o topico para confirmed\"\n    }\n  ],\n  \"warnings\": []\n}",
      "relacionados": [],
      "fontes_principais": [],
      "kb_exemplars": [],
      "tipo": "matrix",
      "caminho": "<generated>"
    },
    {
      "id": "matriz-confianca-wwp",
      "titulo": "Matriz de confianca wwp",
      "stack_profile": "wwp",
      "frameworks": [],
      "tags": [
        "matriz-confianca",
        "wwp"
      ],
      "confianca": "confirmado",
      "fonte_tipo": "matrix",
      "texto": "{\n  \"stack_profile\": \"wwp\",\n  \"topics\": [\n    {\n      \"topic_id\": \"transaction-and-bc\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?2277%2CBusiness+Component+variables+methods=\",\n        \"https://wiki.genexus.com/commwiki/wiki?31696%2CBusiness+Component+Update+method=\",\n        \"https://wiki.genexus.com/commwiki/wiki?8546%2CFunctions+in+Transactions=\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"procedure-and-api\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?28213,Procedures+Category\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"data-provider-and-sdt\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?56081%2CData+Provider+property+in+Attributes%2FVariables=\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+lab\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"screen-authoring\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?15974,Web+Panel+object\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"kb+manual-checklist\",\n      \"status\": \"strong_signal\"\n    },\n    {\n      \"topic_id\": \"validation-and-gxtest\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?46652,GXtest+Category\"\n      ],\n      \"vendor_practice_sources\": [],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [],\n      \"validation_mode\": \"lab+gxtest\",\n      \"status\": \"weak_signal\"\n    },\n    {\n      \"topic_id\": \"wwp-screen-authoring\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?15974,Web+Panel+object\"\n      ],\n      \"vendor_practice_sources\": [\n        \"https://docs.workwithplus.com/web\",\n        \"https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=\",\n        \"https://docs.workwithplus.com/com.wiki.wiki?759%2CWorking+without+base+table%2C=\"\n      ],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [\n        \"ExternalProject: PessoaWW\",\n        \"ExternalProject: SolicitacaoServicoWW\",\n        \"ExternalProject: WWPBaseObjects.LoadMenu_GAMMenu\"\n      ],\n      \"validation_mode\": \"kb+lab-wwp\",\n      \"status\": \"confirmed\"\n    },\n    {\n      \"topic_id\": \"wwp-dynamic-forms\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?56081%2CData+Provider+property+in+Attributes%2FVariables=\"\n      ],\n      \"vendor_practice_sources\": [\n        \"https://docs.workwithplus.com/web\"\n      ],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [\n        \"ExternalProject: WorkWithPlus.DynamicForms.WWP_FormWW\",\n        \"ExternalProject: WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC\"\n      ],\n      \"validation_mode\": \"kb+lab-wwp\",\n      \"status\": \"confirmed\"\n    },\n    {\n      \"topic_id\": \"wwp-gam-integration\",\n      \"official_sources\": [\n        \"https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=\"\n      ],\n      \"vendor_practice_sources\": [\n        \"https://docs.workwithplus.com/wiki?60%2CToc%3AGAM+%2B+WorkWithPlus%2C=\"\n      ],\n      \"community_sources\": [\n        \"https://stackoverflow.com/tags/genexus\"\n      ],\n      \"kb_evidence\": [\n        \"ExternalProject: GAMWWUsers\",\n        \"ExternalProject: GAMWWRoles\",\n        \"ExternalProject: WWPBaseObjects.LoadMenu_GAMMenu\"\n      ],\n      \"validation_mode\": \"kb+lab-wwp\",\n      \"status\": \"confirmed\"\n    }\n  ],\n  \"coverage_summary\": {\n    \"topic_count\": 8,\n    \"official_topic_count\": 8,\n    \"vendor_topic_count\": 3,\n    \"community_topic_count\": 8\n  },\n  \"missing_evidence\": [\n    \"transaction-and-bc\",\n    \"procedure-and-api\",\n    \"data-provider-and-sdt\",\n    \"validation-and-gxtest\"\n  ],\n  \"gap_details\": [\n    {\n      \"topic_id\": \"transaction-and-bc\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"procedure-and-api\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"data-provider-and-sdt\",\n      \"motivo\": \"a KB e a base oficial sustentam o tema, mas ainda falta uma prova de laboratorio controlada para elevar a cobertura\",\n      \"evidencia_que_falta\": \"laboratorio reprodutivel com objeto exemplar e resultado validado\",\n      \"criterio_de_saida\": \"registrar laboratorio concluido e promover o topico para confirmed\"\n    },\n    {\n      \"topic_id\": \"validation-and-gxtest\",\n      \"motivo\": \"o tema depende de automacao de validacao mais forte do que a leitura estrutural da KB\",\n      \"evidencia_que_falta\": \"suite GXtest ou equivalente comprovando o fluxo de validacao\",\n      \"criterio_de_saida\": \"adicionar prova automatizada recorrente e promover o topico para confirmed\"\n    }\n  ],\n  \"warnings\": []\n}",
      "relacionados": [],
      "fontes_principais": [],
      "kb_exemplars": [],
      "tipo": "matrix",
      "caminho": "<generated>"
    }
  ],
  "counts": {
    "portal": 48,
    "skill": 18,
    "matrix": 3
  },
  "maturity_counts": {
    "audited": 7,
    "operational": 11,
    "seed": 0
  },
  "maturity_criteria": {
    "seed": "estrutura minima valida com metadata e secoes obrigatorias",
    "operational": "referencias, workflow, guardrails e outputs completos para uso recorrente",
    "audited": "coberta por validacao estrutural automatica e consumida pelos exportadores sem excecao"
  }
}