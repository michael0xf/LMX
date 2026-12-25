"""Load explicit LMX adapters without promoting C declarations to link-tested symbols.

A retained C record identifies the card, even for a curl warning macro. The
public signature and the action on that card come from the actual LM2 body.
"""
from pathlib import Path
import json
import re

from call_syntax import format_actuals
from native_bindings import native_call_arguments
from native_type_table import read_table, split_public_type
from lmx_declarations import inspection_line
from package_notation import package_path

MANIFEST = "help/typed_adapters.json"


def _alias_tokens(code, number):
    """Read an inline alias or a member of an indented @Signature block."""
    line = inspection_line(code[number - 1])
    tokens = line.split()
    if len(tokens) == 4 and tokens[2] == ":=" and tokens[3].startswith("@(") and tokens[3].endswith(")"):
        tokens[3] = tokens[3][2:-1]
    if len(tokens) == 3 and tokens[1] == ":=":
        depth = len(line) - len(line.lstrip())
        for previous in reversed(code[:number - 1]):
            if not previous.strip() or previous.lstrip().startswith("#"):
                continue
            if len(previous) - len(previous.lstrip()) < depth:
                if re.fullmatch(r"@[A-Za-z_]\w*:", previous.strip()):
                    return [previous.strip(), *tokens]
                break
    return tokens


def load_adapters(root, snapshots=None, *, verify_sources=True):
    from build_adapter_drafts import source_locations

    root = Path(root).resolve()
    if not (root / MANIFEST).exists():
        return {}
    captured = {} if snapshots is None else snapshots

    def read(path):
        if path not in captured:
            captured[path] = path.read_bytes()
        return captured[path].decode("utf-8")

    table = root / "types/type_table.lmx"
    read(table)
    base = read_table(table).by_name
    files, lines, result, seen = {}, {}, {}, set()
    for eid, entry in json.loads(read(root / MANIFEST)).items():
        filename, path = entry["file"], entry["path"]
        if not re.fullmatch(r'\w+\.lm2', filename) or path in seen:
            raise ValueError("Invalid typed adapter file or duplicate path: " + path)
        seen.add(path)
        source = "bindings/typed/" + filename
        if source not in files:
            text = read(root / source)
            # The manifest retains graph coordinates. In an adapter file
            # the initial coordinate comes from the filename. An extracted
            # fragment can still carry its own explicit graph root.
            package = Path(filename).stem
            prefix = filename if path.startswith(package + "\\") else None
            files[source] = text.splitlines(), source_locations(text, prefix)
            for name in re.findall(r'^include: "([\w.]+\.h)"', text, re.M):
                if (root / source).with_name(name).is_file():
                    read((root / source).with_name(name))
        code, loc = files[source]
        namespace, name = path.rsplit("\\", 1)
        alias = _alias_tokens(code, loc[path])
        # Convert only the first step of an actual file reference. A name
        # further down the path can be identical to the package name.
        body = alias[-1].replace(".", "\\", 1)
        group = body.rsplit("\\", 1)[0]
        if (len(alias) != 4 or alias[2] != ":=" or not alias[0].startswith("@") or alias[1] != name
                or alias[-1] != package_path(body) or not body.endswith("\\" + name) or not group.startswith(namespace + "\\")
                or code[loc[namespace + "\\" + alias[0][1:-1]] - 1].split()[-1] != package_path(group)):
            raise ValueError("Typed adapter alias differs from its DATA: " + path)
        line = loc[body]
        data, returns = [], None
        for raw in code[loc[group]:line-1]:
            raw = inspection_line(raw)
            if raw.strip().startswith("#") or not raw.strip():
                continue
            if raw.strip().startswith("return: "):
                returns = raw.strip()[len("return: "):]
                break
            typ, fields = raw.strip().rsplit(": ", 1)
            for field in fields.split():
                if not re.fullmatch(r"[A-Za-z_]\w*", field):
                    raise ValueError("Invalid typed adapter parameter in " + path)
                data.append({"name": field, "type": typ})
        if not returns or [a["name"] for a in data] != list(entry["arguments"]):
            raise ValueError("Review typed adapter parameters: " + path)
        for typ in [returns, *(a["type"] for a in data)]:
            _, _, short = split_public_type(typ)
            if short and short not in base and namespace + "\\" + short not in loc:
                raise ValueError("Unknown LMX type in " + path + ": " + typ)
        args = native_call_arguments({"data": data})
        if "selector" in entry:
            args.insert(1, "c." + entry["selector"])
        call = "c." + entry["target"] + "(" + format_actuals(args) + ")"
        if code[line].strip() != "return: " + call or not code[line-2].endswith("#method-" + eid):
            raise ValueError("Check C call, selector and help anchor at " + path)
        native = Path(entry["source"])
        if native.is_absolute() or ".." in native.parts or native.suffix not in (".c", ".h"):
            raise ValueError("Invalid typed adapter implementation: " + str(native))
        n = entry["line"]
        if type(n) is not int or n < 1:
            raise ValueError("Invalid retained implementation line for " + path)
        if verify_sources:
            if native not in lines:
                lines[native] = read(root.parents[1] / native).splitlines()
            if not n <= len(lines[native]) or not re.search(
                    r"\b" + re.escape(entry["target"]) + r"\b", lines[native][n-1]):
                raise ValueError("Check implementation link for " + path)
        result[eid] = dict(entry, adapter_file=source, body_path=body, body_line=line,
                           data_path=group, data_line=loc[group], library_path=namespace,
                           library_line=loc[namespace], data=data, call=call, **{"return": returns})
    return result


def project_help(records, adapters):
    """Add callable methods only after verifying the original C evidence."""
    result = records.copy()
    for eid, a in adapters.items():
        row = records[eid]
        if row["available"]:
            raise ValueError("A native binding now exists. Reconcile explicit adapter " + eid)
        path = a["path"]
        args = []
        for field in a["data"]:
            ru, en = a["arguments"][field["name"]]
            args.append(dict(field, description_ru=ru, description=en, meaning_kind="typed_adapter"))
        shape = package_path(path) + "(" + format_actuals("input_" + arg["name"] for arg in args) + ")"
        location = dict(path=a["adapter_file"], line=a["body_line"], body_path=a["body_path"])
        result[eid] = dict(row, typed_adapter=a, binding_path=path, available=True,
                           symbol=path.rsplit("\\", 1)[-1], adapter_source=location,
                           arguments=args, argument_contract="fixed", lmx_return_type=a["return"],
                           documentation="typed_adapter", limitations=[], native_build_requirements=[],
                           summary="", details="", returns="", notes="", sources=[],
                           examples=[dict(kind="call_shape", language="lm2", code=shape, note="")])
    return result


def site_index(index, adapters):
    """Route the original documentation anchors and the new public names."""
    if not adapters:
        return index
    available, retained = index["entries"].copy(), index["unavailable"].copy()
    for eid, a in adapters.items():
        row = retained.pop(eid)
        old = set(row.get("old_routes", ()))
        old.update(row.get(key) for key in ("public_path", "alias_path", "body_path"))
        old.discard(None)
        available[eid] = dict(row, **{key: a[key] for key in (
            "adapter_file", "body_line", "body_path", "library_path", "library_line",
            "data_path", "data_line", "data", "return")}, old_routes=sorted(old),
            old_adapter_file=row["adapter_file"], symbol=a["path"].rsplit("\\", 1)[-1],
            public_path=a["path"], alias_path=a["path"], typed=True)
    return dict(index, entries=available, unavailable=retained)
