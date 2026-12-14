#!/usr/bin/env python3
"""Reproduce the bootstrap fixture migration from immutable archived originals.

This is an editing utility, not a compatibility frontend. It never rewrites
an already migrated leading lexical path as a legacy dereference.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("restored_source_edit", Path(__file__).with_name("migrate_restored_sources.py"))
repair = importlib.util.module_from_spec(spec)
spec.loader.exec_module(repair)

# Reviewed old receiver forms, not a file-wide name heuristic. A name that is
# declared in an unrelated method is no evidence of an initializer here.
REVIEWED_NAME_INITIALIZERS = {
    "tests/fixtures/data_forward_atom.lm2": {("int", "a", "b"):
        "The following declaration in the same DATA supplies b=7; read returns a."},
    "tests/fixtures/future_local_outer_binding.lm2": {("int", "y", "x"):
        "The outer x=5 is read before the local x=7 declaration."},
    "tests/fixtures/pointer_depth_outside_actual.lm2": {("@Node", "here", "item"):
        "count reads its own item formal into the local traversal pointer."},
    "tests/fixtures/pointer_depth_recursive_actual.lm2": {("@Node", "here", "item"):
        "count reads its own item formal into the local traversal pointer."},
    "tests/fixtures/recursive_walk_tree.lm2": {("@Node", "here", "item"):
        "count reads its own item formal into the local traversal pointer."},
}


def main():
    paths = sorted((ROOT / "lmx-dev/old/bootstrap").rglob("*.lm2"))
    types = set()
    for path in paths:
        types.update(repair.layout_types(path.read_text()))
    records = []
    for old in paths:
        target = ROOT / "lmx-dev/bootstrap" / old.relative_to(ROOT / "lmx-dev/old/bootstrap")
        source = old.read_text()
        reviewed = REVIEWED_NAME_INITIALIZERS.get(old.relative_to(ROOT / "lmx-dev/old/bootstrap").as_posix(), {})
        pattern = re.compile(r"(?m)^([ \t]*)(?P<typ>@[\w\\]*|int|double|float|size_t):[ \t]+(?P<name>[A-Za-z_]\w*)[ \t]+(?P<value>[A-Za-z_]\w*)[ \t]*$")
        source = pattern.sub(lambda match: match[1] + match["typ"] + ": " + match["name"] + " := " + match["value"]
                             if (match["typ"], match["name"], match["value"]) in reviewed else match[0], source)
        updated, notes = repair.migrate(source, types)
        made = set()

        def pointer_value(match):
            indent, typ, name, value = match.groups()
            if typ in types:
                return match[0]
            made.add(name)
            value = value.strip()
            if value.startswith(":="):
                value = value[2:].strip()
            if not value:
                value = "copy(@" + typ + ")"
            value = repair.dm.migrate_address_paths(value, address_returns=True)
            return indent + name + " :@" + typ + " " + value

        updated = re.sub(r"(?m)^([ \t]*)([A-Z]\w*):[ \t]+([A-Za-z_]\w*)([^\n]*)$", pointer_value, updated)
        for name in sorted(made, key=len, reverse=True):
            updated = re.sub(r"(?<![\w@])@" + re.escape(name) + r"(?![\w\\])", name, updated)
        if target.name == "header_operators.lm2":
            updated = updated.replace(":@lmx", ":@KernelLmx").replace("sizeof(lmx)", "sizeof(KernelLmx)")
        target.write_text(updated)
        records.append({"path": target.relative_to(ROOT).as_posix(), "source": old.relative_to(ROOT).as_posix(),
                        "sourceSha256": hashlib.sha256(old.read_bytes()).hexdigest(),
                        "editedSha256": hashlib.sha256(updated.encode()).hexdigest(), "reviewNotes": notes,
                        "reviewedInitializers": [{"type": key[0], "name": key[1], "value": key[2], "reason": reason}
                                                 for key, reason in reviewed.items()],
                        "runtimeStatus": "NOT_RUN"})
    output = Path(__file__).with_name("bootstrap_source_migration.json")
    output.write_text(json.dumps({"format": "astra-bootstrap-migration-1",
                                 "base": "c2ae59ed5577b1efef62b5d1340e9891d4e80a65", "sources": records},
                                ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"sources": len(records), "nativeLayoutTypes": len(types)}))


if __name__ == "__main__":
    main()
