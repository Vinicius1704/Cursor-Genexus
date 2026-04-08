#!/usr/bin/env python3
"""Generate a reusable inventory and dossier for the ExternalProjectErp XPZ."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

from edit_xpz import dependency_maps, read_export_xml


DEFAULT_DOSSIER = Path("documentacao/analises/2026-04-06-externalproject-erp-xpz-dossie.md")
DEFAULT_INVENTORY = Path("documentacao/analises/2026-04-06-externalproject-erp-xpz-inventario.json")

KEY_OBJECTS = [
    ("GenericLoadRoutine", "Data Provider"),
    ("prCargaSistema", "Procedure"),
    ("K2BListAllMenusInitializations", "Procedure"),
    ("K2BListAllStaticMenus", "Procedure"),
    ("FastStartGAMMenu", "K2BMenu"),
    ("FastStartGAMMenuLoader", "Procedure"),
    ("prAPIClienteEmpresaCRUD", "Procedure"),
    ("APIAtulizaClienteEmpresas", "API"),
    ("Pedido", "Transaction"),
    ("Cliente", "Transaction"),
    ("Produto", "Transaction"),
    ("Usuario", "Transaction"),
    ("Menu", "Transaction"),
    ("WWPedido", "Web Master Panel"),
    ("WWProduto", "Web Master Panel"),
    ("K2BEntityServicesPedido", "Entity Services"),
]

GENEXUS_BASE_PREFIXES = (
    "GeneXus.",
    "GeneXus",
    "GeneXusUnanimo.",
    "GeneXusUnanimo",
    "GeneXusSecurity",
    "GeneXusSecurityCommon",
    "GeneXusCryptography",
    "SecurityAPICommons",
    "Extensions",
    "SignaturePad",
    "GeneXusJWT",
)

OFFICIAL_REFERENCES = [
    {
        "label": "GeneXus - Data Provider object",
        "url": "https://docs.genexus.com/en/wiki?5270%2CCategory%3AData+Provider+object=",
    },
    {
        "label": "GeneXus - Data Providers as Rest Web Services in GeneXus",
        "url": "https://docs.genexus.com/en/wiki?28216%2CData+Providers+as+Rest+Web+Services+in+GeneXus%2C=&_escaped_fragment_=",
    },
    {
        "label": "GeneXus - Output property",
        "url": "https://docs.genexus.com/en/wiki?41037%2COutput+property",
    },
    {
        "label": "GeneXus Wiki - home",
        "url": "https://docs.genexus.com/en/wiki",
    },
    {
        "label": "K2BTools overview",
        "url": "https://wiki.k2btools.com/k2btools/servlet/wiki?21439%2CToc%3AK2BTools+overview=",
    },
    {
        "label": "K2BTools patterns",
        "url": "https://wiki.k2btools.com/k2btools/wiki?21467%2CK2BTools+patterns=",
    },
    {
        "label": "K2B Entity Services - Transaction node",
        "url": "https://wiki.k2btools.com/k2btools/wiki?20435%2CTransaction+%28Entity+Services%29=",
    },
    {
        "label": "K2BEntityServices Settings",
        "url": "https://wiki.k2btools.com/k2btools/wiki?20441%2CK2BEntityServices+Settings=",
    },
    {
        "label": "K2BMenu - Generating the Access Level",
        "url": "https://wiki.k2btools.com/k2btools/wiki?21443%2CGenerating+the+Access+Level=",
    },
    {
        "label": "K2BMenu - How to show the menu in your application",
        "url": "https://wiki.k2btools.com/k2btools/wiki?20750%2CHow+to+show+the+menu+in+your+application=",
    },
    {
        "label": "WorkWithPlus documentation center",
        "url": "https://docs.workwithplus.com/wiki?4674%2CDocumentationCenterWelcomeText%2C=",
    },
    {
        "label": "WorkWithPlus for Web",
        "url": "https://docs.workwithplus.com/web",
    },
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate an inventory and dossier for a GeneXus XPZ.")
    parser.add_argument("xpz_path", help="Path to the .xpz file")
    parser.add_argument("--dossier-out", default=str(DEFAULT_DOSSIER), help="Markdown dossier output path")
    parser.add_argument("--inventory-out", default=str(DEFAULT_INVENTORY), help="JSON inventory output path")
    return parser.parse_args()


def normalize_space(value: str) -> str:
    return " ".join((value or "").split())


def preview_text(value: str, max_lines: int = 12, max_chars: int = 900) -> str:
    text = (value or "").strip()
    if not text:
        return ""

    lines = [line.rstrip() for line in text.splitlines()]
    clipped = lines[:max_lines]
    joined = "\n".join(clipped)
    if len(joined) > max_chars:
        joined = joined[: max_chars - 3].rstrip() + "..."
    if len(lines) > max_lines:
        joined += "\n..."
    return joined


def friendly_identity(value: str) -> str:
    if len(value) > 37 and value[8] == "-" and value[13] == "-" and value[18] == "-" and value[23] == "-" and value[36] == "-":
        return value[37:]
    return value


def parse_properties(node: ET.Element | None) -> dict[str, str]:
    properties: dict[str, str] = {}
    if node is None:
        return properties

    for prop in node.findall("./Property"):
        name = normalize_space(prop.findtext("Name", default=""))
        value = (prop.findtext("Value", default="") or "").strip()
        if name:
            properties[name] = value
    return properties


def parse_parts(obj: ET.Element, part_type_names: dict[str, str]) -> list[dict[str, Any]]:
    parts: list[dict[str, Any]] = []
    for part in obj.findall("./Part"):
        part_name = part_type_names.get(part.attrib.get("type", ""), part.attrib.get("type", ""))
        source_text = part.findtext("Source", default="") or ""
        variables = [var.attrib.get("Name", "") for var in part.findall("./Variable") if var.attrib.get("Name")]
        parts.append(
            {
                "type_name": part_name,
                "source_line_count": len(source_text.splitlines()) if source_text.strip() else 0,
                "has_source": bool(source_text.strip()),
                "source_preview": preview_text(source_text),
                "variable_count": len(variables),
                "variables": variables[:10],
            }
        )
    return parts


def choose_excerpt(parts: list[dict[str, Any]]) -> dict[str, str] | None:
    if not parts:
        return None

    preferred = ("Source", "Service Source", "Rules", "Events", "Web Form", "Layout")
    for preferred_name in preferred:
        for part in parts:
            if part["type_name"] == preferred_name and part["source_preview"]:
                return {"part": part["type_name"], "preview": part["source_preview"]}

    for part in parts:
        if part["source_preview"]:
            return {"part": part["type_name"], "preview": part["source_preview"]}
    return None


def module_path_for(obj: ET.Element, objects_by_guid: dict[str, ET.Element]) -> str:
    module_guid = obj.attrib.get("moduleGuid", "")
    if not module_guid:
        return ""
    module = objects_by_guid.get(module_guid)
    if module is None:
        return ""
    return module.attrib.get("fullyQualifiedName") or module.attrib.get("name", "")


def parent_path_for(obj: ET.Element, objects_by_guid: dict[str, ET.Element]) -> str:
    parent_guid = obj.attrib.get("parentGuid", "")
    if parent_guid and parent_guid in objects_by_guid:
        parent = objects_by_guid[parent_guid]
        return parent.attrib.get("fullyQualifiedName") or parent.attrib.get("name", "")
    return obj.attrib.get("parent", "") or ""


def collect_signals(
    name: str,
    fqn: str,
    module_path: str,
    parent_path: str,
    properties: dict[str, str],
    type_name: str,
) -> list[str]:
    haystack = " ".join(
        [
            name,
            fqn,
            module_path,
            parent_path,
            type_name,
            properties.get("PatternObjectId", ""),
            properties.get("InstanceKey", ""),
            properties.get("ElementKey", ""),
            properties.get("KBObject", ""),
        ]
    ).lower()

    signals: list[str] = []
    if any(token in haystack for token in ("k2b", "k2bfsg")):
        signals.append("K2B")
    if any(token in haystack for token in ("wwp", "workwith", "reportworkwith", "exportworkwith")):
        signals.append("WWP")
    if any(token in haystack for token in ("gam", "genexussecurity")):
        signals.append("GAM")
    if (
        fqn.startswith(GENEXUS_BASE_PREFIXES)
        or module_path.startswith(GENEXUS_BASE_PREFIXES)
        or name.startswith(GENEXUS_BASE_PREFIXES)
    ):
        signals.append("GeneXus base")

    deduped: list[str] = []
    for signal in signals:
        if signal not in deduped:
            deduped.append(signal)
    return deduped


def determine_origin(
    name: str,
    fqn: str,
    module_path: str,
    type_name: str,
    properties: dict[str, str],
    signals: list[str],
) -> str:
    is_generated = properties.get("IsGeneratedObject", "").lower() == "true"

    if name.startswith("K2B") or fqn.startswith("K2BTools.") or fqn.startswith("K2BFSG."):
        return "K2B"
    if name.startswith("GAM") or fqn.startswith("GAM.") or module_path.startswith("GAM"):
        return "GAM"
    if name.startswith("WW") or fqn.startswith("WWPBaseObjects.") or module_path.startswith("WWPBaseObjects"):
        if "K2B" in signals:
            return "hibrido (K2B + WWP)"
        return "WWP"
    if fqn.startswith(GENEXUS_BASE_PREFIXES) or module_path.startswith(GENEXUS_BASE_PREFIXES):
        return "GeneXus base"

    major = [signal for signal in signals if signal in {"K2B", "WWP", "GAM", "GeneXus base"}]
    if is_generated and len(major) >= 2:
        return "hibrido (" + " + ".join(major) + ")"
    if is_generated and major:
        return major[0]

    if type_name in {"Transaction", "Table", "Procedure", "Data Provider", "Structured Data Type", "Domain", "API"}:
        if properties.get("PatternObjectId") and len(major) >= 2:
            return "hibrido (custom + " + " + ".join(major) + ")"
        return "custom"

    return major[0] if major else "custom"


def infer_family(name: str, fqn: str, module_path: str, parent_path: str, type_name: str) -> str:
    haystack = " ".join([name, fqn, module_path, parent_path]).lower()

    if type_name in {"Module", "Folder", "Category"}:
        return "organizacao"
    if type_name in {"Pattern Settings"}:
        return "configuracao de patterns"
    if type_name in {"Theme Class", "Image", "File", "User Control"}:
        return "ui e design system"
    if type_name in {"Domain", "Subtype Group"}:
        return "modelo de dados"
    if type_name == "Structured Data Type":
        return "contrato de dados"
    if type_name == "Table":
        return "persistencia"
    if type_name == "Transaction":
        return "cadastro transacional"
    if type_name == "Entity Services":
        return "pattern de servicos de entidade"
    if type_name == "Trn Form":
        return "pattern de formulario transacional"
    if type_name == "Data Provider":
        return "projecao declarativa de dados"
    if type_name == "API":
        return "api e integracao"
    if type_name == "Web Master Panel":
        return "ui web"
    if type_name == "K2BMenu":
        return "menu e navegacao"
    if "menu" in haystack:
        return "menu e navegacao"
    if any(token in haystack for token in ("notification", "subscription", "eventtype")):
        return "notificacoes e subscriptions"
    if any(token in haystack for token in ("comment", "meeting", "chat", "discussion")):
        return "colaboracao"
    if any(token in haystack for token in ("api", "integration", "rest", "service")):
        return "api e integracao"
    if type_name == "Procedure":
        return "procedimento"
    if type_name == "External Object":
        return "biblioteca externa"
    if type_name == "Data Store":
        return "configuracao de persistencia"
    return "infraestrutura"


def entity_hint(name: str) -> str:
    candidates = [
        "K2BEntityServices",
        "K2BTrnForm",
        "ExportWW",
        "ReportWW",
        "WW",
        "prAPI",
        "API",
        "GridConfiguration",
    ]
    cleaned = name
    for prefix in candidates:
        if cleaned.startswith(prefix):
            cleaned = cleaned[len(prefix) :]
            break
    return cleaned or name


def infer_role(
    name: str,
    description: str,
    type_name: str,
    family: str,
    properties: dict[str, str],
    parts: list[dict[str, Any]],
) -> str:
    entity = entity_hint(name)

    if name == "GenericLoadRoutine":
        return "Data Provider central para montar estrutura hierarquica de permissoes e grupos."
    if type_name == "Table":
        return f"Estrutura fisica persistida da entidade {entity}."
    if type_name == "Transaction":
        return f"Objeto transacional principal da entidade {entity}."
    if type_name == "Entity Services":
        return f"Metadados K2B Entity Services para a entidade {entity}."
    if type_name == "Trn Form":
        return f"Metadados de formulario K2B para a entidade {entity}."
    if type_name == "Data Provider":
        if properties.get("idISWEBSERVICE", "").lower() == "true":
            return f"Data Provider exposto como servico de leitura para {entity}."
        return f"Data Provider usado para montar dados de {entity}."
    if type_name == "Structured Data Type":
        return f"Contrato de dados reutilizavel para {entity}."
    if type_name == "Domain":
        return f"Padronizacao de tipo e validacao compartilhada para {entity}."
    if type_name == "Web Master Panel":
        if name.startswith("WW"):
            return f"Listagem/manutencao Work With da entidade {entity}."
        return f"Painel web mestre para {entity}."
    if type_name == "K2BMenu":
        return f"Definicao de menu K2B/GAM para {entity}."
    if type_name == "Procedure":
        if name.startswith("ExportWW"):
            return f"Exportacao gerada do Work With da entidade {entity}."
        if name.startswith("ReportWW"):
            return f"Relatorio gerado do Work With da entidade {entity}."
        if name.startswith("prAPI"):
            return f"Rotina interna de integracao/API para {entity}."
        if "menu" in name.lower():
            return "Procedimento de carga, inicializacao ou adaptacao de menu."
        if properties.get("CALL_PROTOCOL", "").upper() == "HTTP":
            return "Procedimento acessivel por protocolo HTTP."
        if any(part["type_name"] == "Service Source" for part in parts):
            return "Procedimento/servico com definicao de contrato de API."
        return f"Procedimento de apoio para {entity}."
    if type_name == "API":
        return f"Fachada de API para {entity}."
    if type_name in {"Module", "Folder", "Category"}:
        return f"Agrupador logico para {description or entity}."
    if type_name == "Pattern Settings":
        return f"Configuracao global do pattern {name}."
    if type_name in {"Theme Class", "Image", "File", "User Control"}:
        return f"Recurso visual/UX usado por {description or entity}."
    if family == "notificacoes e subscriptions":
        return f"Componente de notificacao/subscription ligado a {entity}."
    if family == "colaboracao":
        return f"Componente de colaboracao ligado a {entity}."
    return f"Objeto do projeto relacionado a {description or entity}."


def build_observations(
    properties: dict[str, str],
    parts: list[dict[str, Any]],
    signals: list[str],
    origin: str,
) -> list[str]:
    observations: list[str] = []
    if signals:
        observations.append("sinais-framework=" + ", ".join(signals))
    if properties.get("PatternObjectId"):
        observations.append("pattern=" + properties["PatternObjectId"])
    if properties.get("IntegratedSecurityPermissionPrefix"):
        observations.append("perm-prefix=" + properties["IntegratedSecurityPermissionPrefix"])
    if properties.get("CALL_PROTOCOL"):
        observations.append("call-protocol=" + properties["CALL_PROTOCOL"])
    if properties.get("WEB_COMP"):
        observations.append("web-comp=" + properties["WEB_COMP"])
    if properties.get("URLAccess"):
        observations.append("url-access=" + properties["URLAccess"])
    if properties.get("IsGeneratedObject"):
        observations.append("generated=" + properties["IsGeneratedObject"])
    if properties.get("OutputSDT"):
        observations.append("output-sdt=" + friendly_identity(properties["OutputSDT"]))
    if properties.get("DPRV_WSPROTOCOL"):
        observations.append("dp-rest=" + properties["DPRV_WSPROTOCOL"])
    if properties.get("idISWEBSERVICE"):
        observations.append("expose-ws=" + properties["idISWEBSERVICE"])
    if properties.get("KBObject"):
        observations.append("kb-object=" + friendly_identity(properties["KBObject"]))
    if properties.get("Theme"):
        observations.append("theme=" + properties["Theme"].split("-")[-1])
    source_parts = [part["type_name"] for part in parts if part["has_source"]]
    if source_parts:
        observations.append("parts-com-source=" + ", ".join(source_parts[:6]))
    if origin.startswith("custom") and signals:
        observations.append("customizacao apoiada em frameworks")
    return observations[:10]


def entry_sort_key(entry: dict[str, Any]) -> tuple[str, str]:
    return (entry["type_name"], entry["fully_qualified_name"] or entry["name"])


def summarize_module_counts(entries: list[dict[str, Any]], top_n: int = 20) -> list[tuple[str, int]]:
    counter = Counter(entry["module"] or "<sem-modulo>" for entry in entries if entry["type_name"] not in {"Module"})
    return counter.most_common(top_n)


def summarize_recent(entries: list[dict[str, Any]], top_n: int = 20) -> list[dict[str, Any]]:
    sortable = [entry for entry in entries if entry["last_update"]]
    sortable.sort(key=lambda entry: entry["last_update"], reverse=True)
    return sortable[:top_n]


def select_key_objects(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    selected: list[dict[str, Any]] = []
    for name, type_name in KEY_OBJECTS:
        for entry in entries:
            if entry["name"] == name and entry["type_name"] == type_name:
                selected.append(entry)
                break
    return selected


def render_counter(counter: Counter[str], limit: int | None = None) -> list[str]:
    items = counter.most_common(limit)
    return [f"- {name}: {count}" for name, count in items]


def render_excerpt(entry: dict[str, Any]) -> list[str]:
    lines = [
        f"### {entry['fully_qualified_name'] or entry['name']} [{entry['type_name']}]",
        f"- Origem provavel: {entry['provavel_origem']}",
        f"- Familia funcional: {entry['familia_funcional']}",
        f"- Papel provavel: {entry['papel_provavel']}",
    ]
    if entry["observacoes"]:
        lines.append(f"- Observacoes: {'; '.join(entry['observacoes'])}")
    excerpt = entry.get("exemplo_fonte")
    if excerpt:
        lines.append(f"- Trecho ({excerpt['part']}):")
        lines.append("")
        lines.append("```text")
        lines.extend(excerpt["preview"].splitlines())
        lines.append("```")
    return lines


def render_inventory_section(entries: list[dict[str, Any]]) -> list[str]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for entry in sorted(entries, key=entry_sort_key):
        grouped[entry["type_name"]].append(entry)

    lines = ["## Cobertura objeto por objeto", ""]
    for type_name in sorted(grouped):
        lines.append(f"### {type_name} ({len(grouped[type_name])})")
        for entry in grouped[type_name]:
            label = entry["fully_qualified_name"] or entry["name"]
            module_label = entry["module"] or "<sem-modulo>"
            lines.append(
                f"- {label} - origem: {entry['provavel_origem']}; modulo: {module_label}; "
                f"familia: {entry['familia_funcional']}; papel: {entry['papel_provavel']}"
            )
        lines.append("")
    return lines


def build_dossier(
    xpz_path: Path,
    xml_name: str,
    root: ET.Element,
    entries: list[dict[str, Any]],
) -> str:
    kmw = root.find("./KMW")
    source = root.find("./Source")
    source_version = source.find("./Version") if source is not None else None

    type_counter = Counter(entry["type_name"] for entry in entries)
    origin_counter = Counter(entry["provavel_origem"] for entry in entries)
    signal_counter = Counter(signal for entry in entries for signal in entry["framework_signals"])
    family_counter = Counter(entry["familia_funcional"] for entry in entries)

    module_counts = summarize_module_counts(entries)
    recent = summarize_recent(entries)
    key_objects = select_key_objects(entries)

    lines: list[str] = [
        "# Dossie tecnico do XPZ ExternalProjectErp",
        "",
        f"- Arquivo analisado: `{xpz_path}`",
        f"- XML interno: `{xml_name}`",
        f"- Objetos inventariados: `{len(entries)}`",
        f"- KMW: `{kmw.findtext('MajorVersion', default='').strip()}.{kmw.findtext('MinorVersion', default='').strip()}` build `{kmw.findtext('Build', default='').strip()}`" if kmw is not None else "- KMW: <desconhecido>",
        f"- KB/version: `{source_version.attrib.get('name', '')}`" if source_version is not None else "- KB/version: <desconhecido>",
        "",
        "## Leitura executiva",
        "",
        "O XPZ mostra uma base ERP grande e fortemente automatizada. A espinha dorsal de produtividade esta em "
        "K2BTools, com uso real de K2BEntityServices, K2BTrnForm e K2BMenu, enquanto WorkWithPlus aparece de forma "
        "cirurgica nos objetos `WW*`, exportacoes/relatorios e `WWPBaseObjects`. A seguranca e navegacao estao "
        "acopladas ao GAM, e as alteracoes mais recentes se concentram em permissao/menu (`GenericLoadRoutine`, "
        "`K2BListAllMenusInitializations`, `FastStartGAMMenu`) e integracoes de cliente/empresa.",
        "",
        "## Mapa geral da KB",
        "",
        "### Tipos de objeto mais presentes",
        *render_counter(type_counter, limit=15),
        "",
        "### Origem provavel",
        *render_counter(origin_counter, limit=15),
        "",
        "### Sinais de framework",
        *render_counter(signal_counter, limit=10),
        "",
        "### Familias funcionais",
        *render_counter(family_counter, limit=15),
        "",
        "### Modulos/pais logicos mais densos",
    ]

    for module_name, count in module_counts:
        lines.append(f"- {module_name}: {count}")

    lines.extend(
        [
            "",
            "## Como esse projeto parece funcionar",
            "",
            "### GeneXus base",
            "A base usa o conjunto tradicional de objetos GeneXus para modelagem e geracao: `Table`, `Transaction`, "
            "`Procedure`, `Data Provider`, `Structured Data Type`, `Domain`, `Web Master Panel`, `Theme Class`, "
            "`Image`, `User Control` e `External Object`. O inventario mostra separacao clara entre modelagem "
            "persistente (`Table`/`Transaction`), contratos de dados (`SDT`), orquestracao (`Procedure`/`Data Provider`) "
            "e UI (`Web Master Panel`/themes).",
            "",
            "### GAM e seguranca",
            "A seguranca nao esta so em objetos `GAM*`; ela aparece espalhada em propriedades como "
            "`IntegratedSecurityPermissionPrefix`, em menus K2B com integracao GAM e em rotinas recentes de carga de "
            "permissoes. A combinacao entre `GenericLoadRoutine`, `FastStartGAMMenu`, `K2BListAllStaticMenus` e "
            "`K2BListAllMenusInitializations` sugere um bootstrap que sincroniza menu/permissoes para consumo da UI.",
            "",
            "### K2BTools",
            "A base eh majoritariamente K2B-driven. Isso aparece no volume de objetos `K2B*`, `K2BFSG*`, `Entity Services`, "
            "`Trn Form`, `Notifications`, `Comments`, `Meetings`, `ControlTypes` e `DesignSystems.Aries`. Nas transacoes "
            "de negocio, o objeto central costuma ser custom (`Pedido`, `Cliente`, `Produto`, `Usuario`, `Menu`), mas ele "
            "recebe geracao complementar por `K2BEntityServices`, formularios K2B e navegacao/menu automatizados.",
            "",
            "### WorkWithPlus",
            "WorkWithPlus nao domina a KB, mas esta presente de forma relevante. O inventario mostra `Pattern Settings` "
            "`WorkWith`, `WWPBaseObjects`, `WW*` (ex.: `WWPedido`) e pares `ExportWW*`/`ReportWW*`. A leitura mais segura "
            "eh que existe uma camada Work With/UX adicional convivendo com K2B, formando objetos hibridos em torno de "
            "entidades de negocio selecionadas.",
            "",
            "### Dominio ERP e customizacoes recentes",
            "As entidades de negocio e integracao indicam um ERP focado em cadastros, pedidos, clientes, produtos, usuario, "
            "menu e carga de configuracoes/permissoes. As alteracoes mais recentes reforcam duas frentes: "
            "1) sincronizacao de menu/permissoes/GAM e 2) integracao de cliente-empresa por API/procedures.",
            "",
            "## Objetos recentes e criticos",
            "",
        ]
    )

    for entry in recent[:15]:
        lines.append(
            f"- {entry['fully_qualified_name'] or entry['name']} [{entry['type_name']}] - "
            f"ultimo update: {entry['last_update']} - origem: {entry['provavel_origem']}"
        )

    lines.extend(["", "## Objetos-chave com trechos reais", ""])
    for entry in key_objects:
        lines.extend(render_excerpt(entry))
        lines.append("")

    lines.extend(
        [
            "## Como pensar esse projeto",
            "",
            "- Pense primeiro nas entidades de negocio custom (`Transaction` + `Table` + `SDT` + `Procedure`/`API`).",
            "- Depois valide quais patterns orbitam a entidade: `K2BEntityServices`, `Trn Form`, `WW*`, exportacao e relatorio.",
            "- Para navegacao e seguranca, trate menu/permissao/GAM como um subsistema proprio.",
            "- Para mudancas em UI, verifique o tema `AriesCustom`, `K2BTools.DesignSystems.Aries` e qualquer `WW*` relacionado.",
            "- Para integracoes, priorize `API*`, `prAPI*`, `Data Provider` e SDTs de contrato antes de editar transacoes.",
            "- Quando houver duvida entre K2B e WorkWithPlus, a base atual pende mais para K2B; WorkWithPlus parece complementar.",
            "",
            "## Referencias oficiais consultadas",
            "",
        ]
    )

    for ref in OFFICIAL_REFERENCES:
        lines.append(f"- {ref['label']}: {ref['url']}")

    lines.append("")
    lines.extend(render_inventory_section(entries))
    return "\n".join(lines).rstrip() + "\n"


def build_entries(root: ET.Element) -> list[dict[str, Any]]:
    object_type_names, part_type_names = dependency_maps(root)
    objects = root.findall("./Objects/Object")
    objects_by_guid = {obj.attrib.get("guid", ""): obj for obj in objects if obj.attrib.get("guid")}

    entries: list[dict[str, Any]] = []
    for obj in objects:
        type_name = object_type_names.get(obj.attrib.get("type", ""), obj.attrib.get("type", ""))
        name = obj.attrib.get("name", "")
        fqn = obj.attrib.get("fullyQualifiedName", "")
        description = obj.attrib.get("description", "")
        module_path = module_path_for(obj, objects_by_guid)
        parent_path = parent_path_for(obj, objects_by_guid)
        properties = parse_properties(obj.find("Properties"))
        parts = parse_parts(obj, part_type_names)
        signals = collect_signals(name, fqn, module_path, parent_path, properties, type_name)
        origin = determine_origin(name, fqn, module_path, type_name, properties, signals)
        family = infer_family(name, fqn, module_path, parent_path, type_name)
        role = infer_role(name, description, type_name, family, properties, parts)
        observations = build_observations(properties, parts, signals, origin)

        entries.append(
            {
                "name": name,
                "fully_qualified_name": fqn,
                "description": description,
                "guid": obj.attrib.get("guid", ""),
                "type_name": type_name,
                "parent": parent_path,
                "module": module_path,
                "user": obj.attrib.get("user", ""),
                "version_date": obj.attrib.get("versionDate", ""),
                "last_update": obj.attrib.get("lastUpdate", ""),
                "framework_signals": signals,
                "provavel_origem": origin,
                "familia_funcional": family,
                "papel_provavel": role,
                "observacoes": observations,
                "propriedades_relevantes": {
                    key: value
                    for key, value in properties.items()
                    if key
                    in {
                        "PatternObjectId",
                        "IntegratedSecurityPermissionPrefix",
                        "CALL_PROTOCOL",
                        "WEB_COMP",
                        "URLAccess",
                        "IsGeneratedObject",
                        "OutputSDT",
                        "DPRV_WSPROTOCOL",
                        "idISWEBSERVICE",
                        "KBObject",
                        "Theme",
                        "InstanceKey",
                        "ElementKey",
                    }
                },
                "parts": parts,
                "exemplo_fonte": choose_excerpt(parts),
            }
        )
    return sorted(entries, key=entry_sort_key)


def inventory_payload(xpz_path: Path, xml_name: str, root: ET.Element, entries: list[dict[str, Any]]) -> dict[str, Any]:
    type_counter = Counter(entry["type_name"] for entry in entries)
    origin_counter = Counter(entry["provavel_origem"] for entry in entries)
    signal_counter = Counter(signal for entry in entries for signal in entry["framework_signals"])

    return {
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "xpz_path": str(xpz_path),
        "xml_entry": xml_name,
        "object_count": len(entries),
        "type_counts": dict(type_counter),
        "origin_counts": dict(origin_counter),
        "framework_signal_counts": dict(signal_counter),
        "references": OFFICIAL_REFERENCES,
        "objects": entries,
    }


def main() -> int:
    args = parse_args()
    xpz_path = Path(args.xpz_path)
    dossier_path = Path(args.dossier_out)
    inventory_path = Path(args.inventory_out)

    xml_name, xml_text = read_export_xml(xpz_path)
    root = ET.fromstring(xml_text)
    entries = build_entries(root)
    payload = inventory_payload(xpz_path, xml_name, root, entries)
    dossier = build_dossier(xpz_path, xml_name, root, entries)

    inventory_path.parent.mkdir(parents=True, exist_ok=True)
    dossier_path.parent.mkdir(parents=True, exist_ok=True)
    inventory_path.write_text(json.dumps(payload, indent=2, ensure_ascii=True), encoding="utf-8")
    dossier_path.write_text(dossier, encoding="utf-8")

    print(f"Inventario salvo em: {inventory_path}")
    print(f"Dossie salvo em: {dossier_path}")
    print(f"Objetos: {len(entries)}")
    for type_name, count in Counter(entry["type_name"] for entry in entries).most_common(10):
        print(f"{type_name}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
