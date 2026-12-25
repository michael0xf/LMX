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


def split_public_type(typ):
    """Separate const, canonical pointer/Array constructors and the base name."""
    qualifier = "const: " if typ.startswith("const: ") else ""
    value = typ[len(qualifier):]
    constructors = re.match(r"(?:(?:@|\[[^\[\]]*\])(?:\([1-9][0-9]*\))?)*", value)[0]
    return qualifier, constructors, value[len(constructors):]


def is_array_borrow(typ):
    """Whether a public formal points directly to one Array descriptor."""
    if not typ:
        return False
    qualifier, _, _ = split_public_type(typ)
    return bool(re.match(r"@(?:\(1\))?\[", typ[len(qualifier):]))


def add_pointer_levels(typ, depth):
    """Keep const outside all pointer levels when composing a public TYPE."""
    qualifier, pointers, base = split_public_type(typ)
    return qualifier + "@" * depth + pointers + base


def _composite_public_type(typ):
    qualifier, pointers, _ = split_public_type(typ)
    return bool(qualifier or pointers or typ.startswith("[]"))


class TypeTable:
    def __init__(self, rows, *, path=None, sha256=""):
        self.rows = rows
        self.path = Path(path) if path is not None else None
        self.sha256 = sha256
        self.by_name, self.by_source, self.by_public_type = {}, {}, {}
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
                if not _composite_public_type(name) or previous["binding"] != row["binding"]:
                    raise TypeTableError("One public type has different native declarations: " + name)
            # Several retained C declarations can use one standard LMX form.
            # Recover their ABI through source + role, never through by_name.
            self.by_public_type.setdefault(name, []).append(row)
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
    from lmx_declarations import inspection_line
    path = Path(path)
    content = path.read_bytes()
    rows, row, version, root, types, case = {}, None, None, False, False, False
    for number, raw in enumerate(content.decode("utf-8").splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        normalized = inspection_line(raw)
        if normalized != raw:
            raw = normalized.replace(" := ", " ", 1)
        if raw == "TypeTable:" and not root:
            root = True
            continue
        if root and (match := re.fullmatch(r"    int: version ([0-9]+)", raw)) and version is None:
            version = int(match[1])
            continue
        if root and raw == "    Types:" and not types:
            types = True
            continue
        if types and raw == "        case:" and not case:
            case = True
            continue
        if case and raw.startswith("            "):
            raw = raw[4:]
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


def standard_native_shape(source, role, table=None):
    """Return (const, pointer depth, C base) for scalar/pointer declarators.

    Arrays are projected separately as references to LMX Array descriptors.
    Callbacks, inner pointer qualifiers, volatile and unknown declaration
    macros keep their exact native declaration. Known outer const/restrict
    qualifiers remain in the field's C registration; the public TYPE uses
    ordinary LMX const and pointer syntax.
    """
    table = table or load_table()
    source = normalize(source)
    if any(character in source for character in "()[]"):
        return None
    words = source.split()
    outer_const = False
    if "*" in words:
        while words and words[-1] in {"const", "restrict", "__restrict", "__restrict__"}:
            outer_const |= words.pop() == "const"
    depth = 0
    while words and words[-1] == "*":
        depth += 1
        words.pop()
    base_const = bool(words and words[0] == "const")
    if base_const:
        words.pop(0)
    if words and words[-1] == "const":
        base_const = True
        words.pop()
    base = " ".join(words)
    if (not base or set(words) & {"const", "volatile", "restrict", "__restrict", "__restrict__"}
            or "*" in words):
        return None
    if not (table.lookup(base, role) or IDENT.fullmatch(base)
            or re.fullmatch(r"(?:struct|union|enum) [A-Za-z_]\w*", base)):
        return None
    return base_const or outer_const, depth, base


def standard_native_array_shape(source, role):
    """Return (element C declaration, LMX axes) for a proven Array shape.

    A C formal's outer bound does not constrain its adjusted pointer TYPE.
    Keep that bound in the native registration and expose one unspecified
    outer LMX axis. Inner extents remain part of the complete array TYPE;
    only explicit integer extents can be transferred without interpreting
    C macros as LMX expressions. A raw C pointer-to-array does not by itself
    establish whether one Array object or a sequence of rows is borrowed;
    its native contract requires a separately reviewed adapter.
    """
    source = normalize(source)
    array = re.fullmatch(r"(.+?)((?: \[[^\[\]]*\])+)", source)
    if array is None:
        return None
    element, written_axes = array.groups()
    axes = [value.strip() for value in re.findall(r"\[([^\[\]]*)\]", written_axes)]
    if role != "parameter" or "(" in element or ")" in element:
        return None
    if set(TOKENS.findall(axes[0])) & {"const", "volatile", "restrict", "__restrict", "__restrict__", "static"}:
        return None
    inner_axes, prefix = axes[1:], "[]"
    if any(not re.fullmatch(r"0|[1-9][0-9]*", extent) for extent in inner_axes):
        return None
    return element, prefix + "".join("[" + extent + "]" for extent in inner_axes)


def _standard_public_type(source, role, component, table):
    array = standard_native_array_shape(source, role)
    if array:
        element_source, axes = array
        element = _standard_public_type(element_source, role, component, table)
        if element is None:
            return None
        public, declaration = element
        qualifier, constructors, base = split_public_type(public)
        return qualifier + "@" + axes + constructors + base, declaration
    shape = standard_native_shape(source, role, table)
    if shape is None:
        return None
    const, depth, base = shape
    common = table.lookup(base, role)
    declaration = None
    if base == "void" and depth:
        name = ""
    elif common:
        name = common["lmxType"]
    else:
        name = _local_name(base, component, table)
        declaration = {"name": name, "cType": base, "cRole": "any", "binding": "native_alias"}
    public = add_pointer_levels(name, depth)
    return (("const: " if const else "") + public), declaration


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
    qualifier, pointers, base = split_public_type(native_type)
    depth = sum(int(compact) if compact else 1
                for compact in re.findall(r"@(?:\(([1-9][0-9]*)\))?", pointers))
    if not base:
        return native_type, None
    # A bare registered name is already LMX. In particular, bootstrap bool
    # and ssize_t have different C boundaries from c.bool and c.ssize_t.
    if not base.startswith("c.") and base in table.by_name:
        return native_type, None
    if qualifier:
        raise TypeTableError("An unregistered native TYPE has an LMX modifier: " + native_type)
    alias_map = {value["name"]: value for value in aliases}
    c_name = base[2:] if base.startswith("c.") else base
    alias = alias_map.get(c_name)
    if base.startswith("c.lmx_") and re.search(r"_[0-9a-f]{10}$", base) and alias is None:
        raise TypeTableError("Generated native alias has no exact source: " + base)
    source = alias["source"] if alias else c_name
    source_role = alias["role"] if alias else role
    common = table.lookup(source, source_role)
    nested_array_address = bool(depth and standard_native_array_shape(source, source_role))
    if common and not nested_array_address:
        return add_pointer_levels(common["lmxType"], depth), None
    standard = None if nested_array_address else _standard_public_type(source, source_role, component, table)
    if standard:
        public, declaration = standard
        if declaration and not base.startswith("c."):
            raise TypeTableError("Native base type is absent from the settings: " + base)
        return add_pointer_levels(public, depth), declaration
    pointer = re.fullmatch(r"(.+?)((?: \*)+)", normalize(source))
    if pointer:
        source, stars = pointer.groups()
        depth += stars.count("*")
        if source == "void":
            return "@" * depth, None
        common = table.lookup(source, source_role)
        if common:
            return add_pointer_levels(common["lmxType"], depth), None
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
    return [key + " :[]char " + json.dumps(value, ensure_ascii=False) for key, value in values.items()]


def lower_native_type_declarations(text, records, *, adapter_file=None):
    """Project registered DATA and its Array-storage calls for an older compiler.

    The returned source belongs in the repository-root build, not in the readable catalogue.
    Every replacement is bounded by the registered DATA path and field name;
    only the corresponding native call loses its Array-storage projection when
    its formal already has a raw C pointer TYPE. Other CODE is untouched.
    """
    from build_adapter_drafts import source_locations
    from native_bindings import native_call_text
    from lmx_declarations import inspection_line, single

    records = list(records.values() if isinstance(records, dict) else records)
    records = [r for r in records if r.get("body_line") is not None and r.get("native_types")
               and (adapter_file is None or r.get("adapter_file") == adapter_file)]
    if adapter_file is None and len({r["adapter_file"] for r in records}) > 1:
        raise TypeTableError("Choose one adapter_file for a compatibility projection")
    source_file = adapter_file or (records[0]["adapter_file"] if records else None)
    locations = source_locations(text, source_file)
    lines = text.splitlines(keepends=True)
    # The older consumer needs one formal per line. Expand only the
    # registered DATA prefix, before assigning native types per argument.
    expansions = {}
    for record in records:
        start = locations.get(record["data_path"])
        if start is None:
            continue
        names = set(record["native_types"]["parameters"])
        indent = len(lines[start - 1]) - len(lines[start - 1].lstrip(" ")) + 4
        for pos in range(start, len(lines)):
            source = lines[pos]
            if not source.strip() or source.lstrip().startswith("#"):
                continue
            if len(source) - len(source.lstrip(" ")) != indent:
                break
            head, sep, tail = source.strip().rpartition(": ")
            if not sep or head == "return":
                break
            fields = tail.split()
            if len(fields) > 1 and all(name in names for name in fields):
                expansions[pos] = [" " * indent + head + ": " + name + "\n" for name in fields]
    if expansions:
        lines = [item for i, line in enumerate(lines) for item in expansions.get(i, [line])]
        locations = source_locations("".join(lines), source_file)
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
                immediate[inspection_line(line.strip()).strip()] = position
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
            rendered = (single(name, item["native_type"]) if name is not None
                        and inspection_line(lines[position].rstrip("\n")) != lines[position].rstrip("\n") else native)
            replacement = " " * indent + rendered + newline
            previous = replacements.setdefault(position, replacement)
            if previous != replacement:
                raise TypeTableError("Shared DATA has conflicting native registrations")
        if any(is_array_borrow(item["lmx_type"]) for item in registration["parameters"].values()):
            body_start = locations.get(record["body_path"])
            if body_start is None:
                raise TypeTableError("Registered native body is absent: " + record["body_path"])
            body_indent = len(lines[body_start - 1]) - len(lines[body_start - 1].lstrip(" ")) + 4
            positions = []
            for position in range(body_start, len(lines)):
                line = lines[position]
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                depth = len(line) - len(line.lstrip(" "))
                if depth < body_indent:
                    break
                positions.append(position)
            public_call = native_call_text(record)
            native_call = native_call_text(record, lower_arrays=False)
            if len(positions) != 1 or lines[positions[0]].strip() not in (public_call, native_call):
                raise TypeTableError("Registered Array-storage call differs from CODE: " + record["body_path"])
            position = positions[0]
            newline = "\n" if lines[position].endswith("\n") else ""
            replacement = " " * body_indent + native_call + newline
            previous = replacements.setdefault(position, replacement)
            if previous != replacement:
                raise TypeTableError("Shared native body has conflicting Array-storage projections")
    changed = len(expansions) + sum(lines[position] != replacement for position, replacement in replacements.items())
    for position, replacement in replacements.items():
        lines[position] = replacement
    return "".join(lines), changed
