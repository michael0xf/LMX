"""Transport declarations and argument routing for the existing nine backend tools.

The worker owns all source checks, parser selection, locks, permissions and
receipts. These declarations intentionally contain no language semantics.
"""
from copy import deepcopy


def field(kind, default=None, *, required=False, **extra):
    result = {"type": kind, **extra}
    if not required:
        result["default"] = default
    return result


TEXT = lambda default="": field("string", default)
NUMBER = lambda default: field("integer", default)
FILES = {"type": "array", "items": {"type": "string"}}
PHASE = field("string", "syntax", enum=["syntax", "static", "translate"])
PAGE = {"offset": NUMBER(0), "limit": NUMBER(100)}


def tool(name, description, properties, required=(), *, destructive=False):
    return {"name": name, "description": description,
            "inputSchema": {"type": "object", "properties": properties,
                            "required": list(required), "additionalProperties": False},
            "annotations": {"readOnlyHint": not destructive, "destructiveHint": destructive,
                            "openWorldHint": False}}


TOOLS = [
    tool("get_spec_rule", "Read an exact current Markdown rule, source lines and section hash through the existing "
         "SpecIndex. Ambiguous topics return candidates; large sections require an explicit larger max_chars.",
         {"topic": field("string", required=True), "max_chars": NUMBER(2600),
          "include_history": field("boolean", False)}, ["topic"]),
    tool("check_file", "Check source without execution or machine-code compilation. syntax without an explicit "
         "entry/closure uses the restored lmx-dev/js-parser for the current repair and distinguishes unsupported "
         "forms from spelling errors. Other phases and explicit producer selections retain the existing worker "
         "gates. This is not full semantic or runtime admission.",
         {"file": field("string", required=True), "phase": PHASE, "closure": TEXT(), "entry": TEXT()}, ["file"]),
    tool("bootstrap", "Explicitly run the existing smoke or full selfHost build; target programs execute. "
         "Never automatic. Existing backend permits, pins and shared locks remain mandatory; this adapter "
         "cannot grant a permit. selfHost may take hours.",
         {"profile": field("string", "smoke", enum=["smoke", "selfHost"])}, destructive=True),
    tool("check_docs_edit", "Use the existing document validators and saved report pagination. "
         "No LMX execution or source edits; reports/logs are derived outputs under build/lmx_dev. "
         "Backend refusals and document findings are returned unchanged.",
         {"files": {"anyOf": [FILES, {"type": "null"}], "default": None}, "budget": NUMBER(2600),
          **PAGE, "report_id": TEXT()}),
    tool("catalogue_build", "Index a manifest, tree or source files with the existing bootstrap parser and "
         "analysis. Saves a derived SQLite catalogue under build/lmx_dev, takes the existing lock, and "
         "does not execute LMX or edit sources. Backend diagnostics and freshness checks are preserved.",
         {"scope": {"anyOf": [FILES, {"type": "string"}]}, "phase": PHASE, "entry": TEXT(), **PAGE, "tree_root": TEXT("lmx-dev/kernel-3")}, ["scope"]),
    tool("query_catalogue", "Read current graph facts with the backend's named query or bounded read-only "
         "SELECT. Existing authorizer, timeout, stale-file checks and pagination apply; no arbitrary SQL writes.",
         {"query": TEXT(), "parameters": {"type": ["object", "null"], "default": None}, "sql": TEXT(),
          **PAGE, "timeout_ms": NUMBER(1000), "tree_root": TEXT("lmx-dev/kernel-3")}),
    tool("check_doc_examples", "Inspect LMX Markdown fences or source files with the restored current JS parser, "
         "independent of lmx-dev/old. Report source structure, spelling errors and unsupported forms separately. "
         "Nearby negative-example prose is marked for review, not hidden. No execution or semantic proof.",
         {"files": deepcopy(FILES), **PAGE}, ["files"]),
    tool("graph_diff", "Compare source graphs from two Git revisions through the existing backend, without "
         "checkout or program execution. Uses its parser and shared lock; source hashes and diagnostics are retained.",
         {"revA": field("string", required=True), "revB": field("string", required=True),
          "files": deepcopy(FILES), **PAGE}, ["revA", "revB", "files"]),
    tool("service_status", "Read the real backend coverage, compiler window, locks and worker identity. "
         "Adds the shared stdlib transport identity and its freshness. Does not open a compiler "
         "window, run a parser/build or claim this adapter is a language reference.", {}),
]
BY_NAME = {item["name"]: item for item in TOOLS}


def matches(value, schema):
    if "anyOf" in schema:
        return any(matches(value, branch) for branch in schema["anyOf"])
    kinds = schema.get("type")
    kinds = kinds if isinstance(kinds, list) else [kinds]
    valid = any({"string": isinstance(value, str), "integer": isinstance(value, int) and not isinstance(value, bool),
                 "boolean": isinstance(value, bool), "object": isinstance(value, dict),
                 "array": isinstance(value, list), "null": value is None}.get(kind, False) for kind in kinds)
    return (valid and ("enum" not in schema or value in schema["enum"])
            and ("items" not in schema or all(matches(item, schema["items"]) for item in value)))


def arguments(name, supplied):
    """Validate transport types without replacing backend semantic validation."""
    schema = BY_NAME[name]["inputSchema"]
    unknown = set(supplied) - set(schema["properties"])
    if unknown:
        raise ValueError("Unknown argument(s): " + ", ".join(sorted(unknown)))
    missing = set(schema["required"]) - set(supplied)
    if missing:
        raise ValueError("Missing argument(s): " + ", ".join(sorted(missing)))
    result = {}
    for key, spec in schema["properties"].items():
        value = supplied[key] if key in supplied else deepcopy(spec.get("default"))
        if not matches(value, spec):
            raise ValueError("Invalid type or value for argument: " + key)
        result[key] = value
    return result


def route(name, values):
    if name == "get_spec_rule":
        return "spec", values
    if name == "service_status":
        return "status", {}
    if name == "check_docs_edit":
        return "docs_check", values
    if name == "query_catalogue":
        return "query", values
    if name == "bootstrap":
        return "run", {"operation": "bootstrap:" + values["profile"], "file": None, "closure": "", "entry": ""}
    if name == "check_file":
        return "run", {"operation": "check:" + values["phase"], "file": values["file"],
                       "closure": values["closure"], "entry": values["entry"]}
    order = {"catalogue_build": ("scope", "phase", "entry", "offset", "limit", "tree_root"),
             "check_doc_examples": ("files", "offset", "limit"),
             "graph_diff": ("revA", "revB", "files", "offset", "limit")}
    return "graph", {"name": name, "arguments": [values[key] for key in order[name]]}
