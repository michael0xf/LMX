#!/usr/bin/env python3
"""Read the draft's ordinary LMX type settings and publish exact native names.

The table is build-time configuration. It is not a new primitive type system,
an ABI classifier, or a replacement for the selected C header. Public names
and their original native requirements are retained together so consumers can
recover the exact C declaration without guessing from the public spelling.
"""
from __future__ import annotations

from copy import deepcopy
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re


TABLE_PATH = Path(__file__).resolve().parents[1] / "types/type_table.lmx"
FORMAT = "lmx.readable-native-types.v1"
IDENT = re.compile(r"[A-Za-z_][A-Za-z_0-9]*\Z")
TOKENS = re.compile(r"[A-Za-z_]\w*|0[xX][0-9A-Fa-f]+|[0-9]+[uUlL]*|\.\.\.|\S")
MAPPED_BINDINGS = {"bootstrap_scalar", "native_alias"}
BINDINGS = MAPPED_BINDINGS | {"numeric_provider", "language_type"}
# These exact C names already name constructor adapters in the same library.
# A readable suffix preserves both declarations in the one ordinary namespace.
CGLM_CONSTRUCTORS = {"vec2", "vec3", "vec4", "ivec2", "ivec3", "ivec4"}


class TypeTableError(ValueError):
    pass


def normalize(source):
    return " ".join(TOKENS.findall(source or ""))


class TypeTable:
    def __init__(self, rows, *, path=None, sha256=""):
        self.rows = rows
        self.path = Path(path) if path is not None else None
        self.sha256 = sha256
        self.by_name, self.by_source = {}, {}
        for key, row in rows.items():
            missing = {"lmxType", "cType", "cSpellings", "cRole", "binding"} - row.keys()
            if missing:
                raise TypeTableError(f"Type row {key} lacks {', '.join(sorted(missing))}")
            if row["binding"] not in BINDINGS or row["cRole"] not in {"any", "parameter", "result"}:
                raise TypeTableError("Unsupported type binding/role: " + key)
            name = row["lmxType"]
            if not name or "c." in name or re.search(r"_[0-9a-f]{10,}(?:$|\\)", name):
                raise TypeTableError("Type row needs a readable LMX name: " + key)
            previous = self.by_name.setdefault(name, row)
            if (normalize(previous["cType"]), previous["binding"]) != (normalize(row["cType"]), row["binding"]):
                raise TypeTableError("One public type has different native declarations: " + name)
            if row["binding"] not in MAPPED_BINDINGS:
                continue
            for spelling in filter(None, row["cSpellings"].split("|")):
                source_key = normalize(spelling), row["cRole"]
                previous = self.by_source.setdefault(source_key, row)
                if previous != row:
                    raise TypeTableError("Ambiguous C spelling/role: " + repr(source_key))

    def lookup(self, source, role):
        source = normalize(source)
        return self.by_source.get((source, role)) or self.by_source.get((source, "any"))


def read_table(path):
    path = Path(path)
    content = path.read_bytes()
    rows, row, version, root, types = {}, None, None, False, False
    for number, raw in enumerate(content.decode("utf-8").splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw == "TypeTable:" and not root:
            root = True
            continue
        if root and (match := re.fullmatch(r"    int: version ([0-9]+)", raw)) and version is None:
            version = int(match[1])
            continue
        if root and raw == "    Types:" and not types:
            types = True
            continue
        if types and (match := re.fullmatch(r"        ([A-Za-z_]\w*):", raw)):
            if match[1] in rows:
                raise TypeTableError("Duplicate type table row: " + match[1])
            row = rows[match[1]] = {}
            continue
        if row is not None and (match := re.fullmatch(r'            \[\]char: ([A-Za-z_]\w*) (".*")', raw)):
            if match[1] in row:
                raise TypeTableError("Duplicate type table field: " + match[1])
            row[match[1]] = json.loads(match[2])
            continue
        raise TypeTableError(f"Unsupported type settings at {path}:{number}: {raw}")
    if version != 1 or not rows:
        raise TypeTableError("Expected a nonempty TypeTable version 1: " + str(path))
    return TypeTable(rows, path=path, sha256=hashlib.sha256(content).hexdigest())


@lru_cache(maxsize=8)
def _cached_table(path, modified, size):
    return read_table(path)


def load_table(path=None):
    path = Path(path or TABLE_PATH).resolve()
    stat = path.stat()
    return _cached_table(str(path), stat.st_mtime_ns, stat.st_size)


def _identifier(value):
    name = re.sub(r"[^A-Za-z_0-9]+", "_", value).strip("_")
    return ("native_" + name if name[:1].isdigit() else name) or "native_value"


def _local_name(source, component, table, *, symbol="", parameter_name="", written_source=""):
    if IDENT.fullmatch(source):
        name = source
        if component.rsplit(":", 1)[-1] == "cglm" and name in CGLM_CONSTRUCTORS:
            name += "_type"
    elif "(" in source and (
            ") (" in normalize(source) or
            re.fullmatch(r"[A-Za-z_][\w\s*]*\([^()*\[\]]*\)", source)):
        # Parameter function declarators such as double() also denote a
        # callback. Parenthesized pointers to arrays take the ordinary branch.
        macro = re.match(r"([A-Za-z_]\w*_FUNC)\s*\(", written_source)
        name = (macro[1] if macro else
                _identifier(symbol + "_" + (parameter_name or "result") + "_callback"))
    else:
        # Every pointer and array level remains explicit in this descriptive
        # identifier. The exact declarator is authoritative, not this name.
        words = TOKENS.findall(source)
        names = []
        for word in words:
            if word == "*":
                names.append("ptr")
            elif word == "[":
                names.append("array")
            elif word == "(":
                names.append("to")
            elif word == ",":
                names.append("and")
            elif word == "...":
                names.append("variadic")
            elif word not in {")", "]"}:
                names.append(word)
        name = _identifier("_".join(names))
    if name in table.by_name:
        name = "native_" + name
    return name


def public_type(native_type, component, aliases=(), *, role="parameter", table=None,
                symbol="", parameter_name="", written_source=""):
    """Return (public TYPE, local declaration or None) without changing ABI."""
    if native_type is None:
        return None, None
    table = table or load_table()
    if native_type == "[]lmx":
        if native_type not in table.by_name:
            raise TypeTableError("The type table must declare the ordinary []lmx carrier")
        return native_type, None
    depth = len(native_type) - len(native_type.lstrip("@"))
    base = native_type[depth:]
    if not base:
        return native_type, None
    # A bare registered name is already LMX. In particular, bootstrap bool
    # and ssize_t have different C boundaries from c.bool and c.ssize_t.
    if not base.startswith("c.") and base in table.by_name:
        return native_type, None
    alias_map = {value["name"]: value for value in aliases}
    c_name = base[2:] if base.startswith("c.") else base
    alias = alias_map.get(c_name)
    if base.startswith("c.lmx_") and re.search(r"_[0-9a-f]{10}$", base) and alias is None:
        raise TypeTableError("Generated native alias has no exact source: " + base)
    source = alias["source"] if alias else c_name
    source_role = alias["role"] if alias else role
    common = table.lookup(source, source_role)
    if common:
        return "@" * depth + common["lmxType"], None
    pointer = re.fullmatch(r"(.+?)((?: \*)+)", normalize(source))
    if pointer:
        source, stars = pointer.groups()
        depth += stars.count("*")
        if source == "void":
            return "@" * depth, None
        common = table.lookup(source, source_role)
        if common:
            return "@" * depth + common["lmxType"], None
    if not base.startswith("c."):
        raise TypeTableError("Native base type is absent from the settings: " + base)
    name = _local_name(source, component, table, symbol=symbol,
                       parameter_name=parameter_name, written_source=written_source)
    declaration = {"name": name, "cType": source,
                   "cRole": source_role if "[" in source or "(" in source else "any",
                   "binding": "native_alias"}
    return "@" * depth + name, declaration


def readable_record(record, *, table=None):
    """Project retained native DATA; repeated application is byte-stable DATA."""
    table = table or load_table()
    result = deepcopy(record)
    old = record.get("native_types", {})
    native_parameters = old.get("parameters", {})
    mappings = {p["name"]: p for p in record.get("parameter_mapping", ())}
    aliases = record.get("native_aliases", ())
    definitions, parameters = {}, {}

    def publish(physical, role, name=""):
        public, declaration = public_type(
            physical, record["component"], aliases, role=role, table=table,
            symbol=record.get("native_symbol", record.get("symbol", "")), parameter_name=name,
            written_source=mappings.get(name, {}).get("c_type", ""))
        if declaration:
            declaration.update(header=record.get("native_header", ""), component=record["component"],
                               target="|".join(sorted(record.get("targets", ()))),
                               source=record.get("source", {}).get("path", ""))
            previous = definitions.setdefault(declaration["name"], declaration)
            if previous != declaration:
                raise TypeTableError("Readable native declarations collide: " + declaration["name"])
        return public

    for field in result["data"]:
        name = field["name"]
        previous = native_parameters.get(name)
        physical = previous["native_type"] if previous else field["type"]
        if previous and field["type"] != previous["lmx_type"]:
            raise TypeTableError("Visible DATA differs from its native type registration: " + name)
        field["type"] = publish(physical, "parameter", name)
        parameters[name] = {"lmx_type": field["type"], "native_type": physical}
    returned = old.get("return")
    physical = returned["native_type"] if returned else record.get("return")
    if returned and record.get("return") != returned["lmx_type"]:
        raise TypeTableError("Visible result differs from its native type registration")
    result["return"] = publish(physical, "result")
    result["native_types"] = {"format": FORMAT, "parameters": parameters,
                              "return": {"lmx_type": result["return"], "native_type": physical},
                              "declarations": [definitions[k] for k in sorted(definitions)]}
    return result


def backend_requirement(record, public_type, *, parameter_name=None):
    """Resolve an actual registered field; changed probe inputs stay changed."""
    registered = record.get("native_types", {})
    item = (registered.get("return") if parameter_name is None else
            registered.get("parameters", {}).get(parameter_name))
    if item is not None and item["lmx_type"] == public_type:
        return item["native_type"]
    return public_type


def library_definitions(records):
    """Combine local declarations, rejecting ambiguity instead of adding IDs."""
    libraries = {}
    occupied = {}
    for record in records:
        path = record["library_path"]
        occupied.setdefault(path, set()).add(record["alias_path"].rsplit("\\", 1)[-1])
        definitions = libraries.setdefault(path, {})
        for declaration in record.get("native_types", {}).get("declarations", ()):
            name = declaration["name"]
            previous = definitions.setdefault(name, deepcopy(declaration))
            if (previous["cType"], previous["cRole"], previous["binding"]) != (declaration["cType"], declaration["cRole"], declaration["binding"]):
                raise TypeTableError("Different C types share public name " + path + "\\" + name)
            for key in ("header", "component", "target", "source"):
                previous[key] = "|".join(sorted(set(filter(None, (previous[key] + "|" + declaration[key]).split("|")))))
    for path, definitions in libraries.items():
        if collision := definitions.keys() & occupied[path]:
            raise TypeTableError("Native type shadows an operation; choose an explicit readable name: " +
                                 path + "\\" + sorted(collision)[0])
    return libraries


def declaration_fields(declaration):
    values = {"lmxType": declaration["name"],
              **{key: declaration[key] for key in ("cType", "cRole", "header", "binding", "component", "target", "source")},
              "status": "EXACT_NATIVE_DECLARATION; DRAFT_TABLE_CONSUMER"}
    return ["[]char: " + key + " " + json.dumps(value, ensure_ascii=False) for key, value in values.items()]


def lower_native_type_declarations(text, records, *, adapter_file=None):
    """Project registered DATA for an older compiler, without editing CODE.

    The returned source belongs in the repository-root build, not in the readable catalogue.
    Every replacement is bounded by the registered DATA path and field name;
    native calls, C snippets, comments and unrelated declarations are untouched.
    """
    from build_adapter_drafts import source_locations

    records = list(records.values() if isinstance(records, dict) else records)
    records = [r for r in records if r.get("body_line") is not None and r.get("native_types")
               and (adapter_file is None or r.get("adapter_file") == adapter_file)]
    if adapter_file is None and len({r["adapter_file"] for r in records}) > 1:
        raise TypeTableError("Choose one adapter_file for a compatibility projection")
    locations = source_locations(text)
    lines = text.splitlines(keepends=True)
    replacements = {}
    for record in records:
        registration = record["native_types"]
        if registration.get("format") != FORMAT:
            raise TypeTableError("Unsupported native type registration: " + record.get("id", ""))
        start = locations.get(record["data_path"])
        if start is None:
            raise TypeTableError("Registered DATA is absent: " + record["data_path"])
        head = lines[start - 1]
        indent = len(head) - len(head.lstrip(" ")) + 4
        immediate = {}
        for position in range(start, len(lines)):
            line = lines[position]
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            depth = len(line) - len(line.lstrip(" "))
            if depth < indent:
                break
            if depth == indent:
                immediate[line.strip()] = position
        expected = [(name, item) for name, item in registration["parameters"].items()]
        if registration["return"]["lmx_type"] is not None:
            expected.append((None, registration["return"]))
        for name, item in expected:
            public = (item["lmx_type"] + ": " + name if name is not None else "return: " + item["lmx_type"])
            native = (item["native_type"] + ": " + name if name is not None else "return: " + item["native_type"])
            position = immediate.get(public, immediate.get(native))
            if position is None:
                raise TypeTableError("Registered formal differs from DATA: " + record["data_path"] + " / " + public)
            newline = "\n" if lines[position].endswith("\n") else ""
            replacement = " " * indent + native + newline
            previous = replacements.setdefault(position, replacement)
            if previous != replacement:
                raise TypeTableError("Shared DATA has conflicting native registrations")
    changed = sum(lines[position] != replacement for position, replacement in replacements.items())
    for position, replacement in replacements.items():
        lines[position] = replacement
    return "".join(lines), changed
