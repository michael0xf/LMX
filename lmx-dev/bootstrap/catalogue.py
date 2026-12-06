"""Read-only export of the bootstrap's retained source graph and analysis facts.

The shape reader is graph._items, shared with GraphEmitter; no second parser or
source-word based binding rules are present here. Temporary row ids are positions
within an export, never TYPE ids or an alternative executable program.
"""
from __future__ import annotations

import hashlib
from dataclasses import asdict
from typing import Any
from graph import _Item, _items
from model import Field, Scope, Signature, Type
from syntax import BootstrapError, Statement, Token, parse_source


def type_text(value: Type | None) -> str | None:
    if value is None:
        return None
    if value.kind == "pointer":
        return "@" + (type_text(value.target) if isinstance(value.target, Type) else "")
    if value.kind == "array":
        return "".join("[" + ("" if axis is None else str(axis)) + "]" for axis in value.extent) + str(type_text(value.target))
    if isinstance(value.target, Scope):
        return "\\".join(value.target.path)
    return value.kind + (":" + value.name if value.name else "")


def export_graph(sources, program=None, backend=None, trees=None, diagnostics=None, phase="syntax"):
    records = []
    statement_nodes = {}
    node_ranges = {}
    children_by_parent = {}
    roots_by_file = {}
    decls_by_object = {}
    next_node = 0
    next_decl = 0
    if trees is None:
        trees = program.source_statements if program is not None else {
            name: parse_source(text, name) for name, text in sources}
    diagnostics = diagnostics or []
    for name, text in sources:
        nodes = []
        rows = {"path": name, "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                "phase": phase, "nodes": nodes, "decls": [], "refs": [], "csym": [],
                "diagnostics": [dict(d) for d in diagnostics if d.get("file", d.get("source")) == name]}
        records.append(rows)
        if name not in trees:
            continue
        def add(kind, parent, idx, head="", type_=None, value=None, tokens=(), context=None):
            nonlocal next_node
            next_node += 1
            starts = [(t.line, t.column) for t in tokens]
            ends = []
            for token in tokens:
                normalized = token.text.replace("\r\n", "\n").replace("\r", "\n")
                lines = normalized.split("\n")
                ends.append((token.line + len(lines) - 1,
                             len(lines[-1]) + 1 if len(lines) > 1 else token.column + len(normalized)))
            start = min(starts) if starts else (1, 1)
            end = max(ends) if ends else start
            row = {"id": next_node, "parent": parent, "idx": idx, "kind": kind,
                   "head": head, "type": type_, "value": value, "line": start[0], "col": start[1],
                   "endLine": end[0], "endCol": end[1], "context": context}
            nodes.append(row)
            node_ranges[next_node] = (name, row)
            children_by_parent.setdefault(parent, []).append(row)
            return next_node
        def tokens_of(item):
            if isinstance(item.value, Token):
                return [item.value]
            return [t for child in item.children for t in tokens_of(child)]
        def spelling(item):
            return "".join(t.text for t in tokens_of(item))
        def item_node(item, parent, idx, context):
            tokens = tokens_of(item)
            if item.kind == "atom":
                token = item.value
                return add("leaf", parent, idx, type_=token.kind, value=token.text, tokens=tokens, context=context)
            head = spelling(item.children[0]) if item.kind == "Frame" and item.children else ""
            nid = add("structure", parent, idx, head, item.kind, tokens=tokens, context=context)
            for index, child in enumerate(item.children):
                item_node(child, nid, index, context)
            return nid
        def statement(stmt, parent, idx, context):
            scope = program.by_node.get(id(stmt)) if program is not None else None
            if scope is not None:
                context = "CODE" if scope.is_method else "DATA"
            fields = _items(stmt.tokens)
            if stmt.children:
                if len(fields) != 1 or fields[0].kind != "Frame":
                    raise BootstrapError("vertical source fields need a Frame in this bootstrap slice", stmt.tokens[0])
                frame = fields[0]
                all_tokens = list(stmt.tokens)
                def collect(children):
                    for child in children:
                        all_tokens.extend(child.tokens)
                        collect(child.children)
                collect(stmt.children)
                nid = add("structure", parent, idx, spelling(frame.children[0]), "Frame", tokens=all_tokens, context=context)
                item_node(frame.children[0], nid, 0, context)
                body = frame.children[1]
                body_id = add("structure", nid, 1, type_="Body", tokens=all_tokens, context=context)
                if body.children:
                    for index, child in enumerate(body.children):
                        item_node(child, body_id, index, context)
                    body_id = add("structure", body_id, len(body.children), type_="Structure", tokens=all_tokens, context=context)
                for index, child in enumerate(stmt.children):
                    statement(child, body_id, index, context)
            else:
                item = fields[0] if len(fields) == 1 else _Item("Expression", children=fields)
                nid = item_node(item, parent, idx, context)
            statement_nodes[id(stmt)] = nid
            return nid
        def all_tokens(statements):
            return [token for stmt in statements for token in [*stmt.tokens, *all_tokens(stmt.children)]]
        root = add("structure", None, 0, type_="Structure", tokens=all_tokens(trees[name]))
        roots_by_file[name] = root
        for index, stmt in enumerate(trees[name]):
            statement(stmt, root, index, None)
    by_file = {row["path"]: row for row in records}
    if program is not None:
        objects = list(program.scopes) + list(program.fields_by_node.values()) + list(program.signatures.values())
        seen = set()
        for obj in objects:
            if id(obj) in seen or obj.node is None or id(obj.node) not in statement_nodes:
                continue
            seen.add(id(obj))
            next_decl += 1
            decls_by_object[id(obj)] = next_decl
            owner = obj.parent if isinstance(obj, Scope) else obj.scope
            role = ("method" if obj.is_method else "group") if isinstance(obj, Scope) else ("CODE" if owner.is_method else "DATA")
            by_file[obj.node.source]["decls"].append({"id": next_decl, "node": statement_nodes[id(obj.node)],
                "name": "\\".join(obj.path) if isinstance(obj, Scope) else "\\".join((*owner.path, obj.name)),
                "type": type_text(obj.type) if isinstance(obj, Field) else "signature" if isinstance(obj, Signature) else "Structure",
                "scope": statement_nodes.get(id(owner.node)) if owner is not None else None, "role": role})
        seen_refs = set()
        def containing(source, position):
            root_id = roots_by_file.get(source)
            if root_id is None:
                return None
            pending = [node_ranges[root_id][1]]
            candidates = []
            while pending:
                row = pending.pop()
                if (row["line"], row["col"]) <= position < (row["endLine"], row["endCol"]):
                    candidates.append(row)
                    pending.extend(children_by_parent.get(row["id"], ()))
            return min(candidates, key=lambda row: (row["endLine"]-row["line"], row["endCol"]-row["col"], row["kind"] != "leaf")) if candidates else None
        for token, spelling_, target in program.resolutions:
            marker = (token.source, token.line, token.column, spelling_, id(target))
            if marker in seen_refs or token.source not in by_file:
                continue
            seen_refs.add(marker)
            occurrence = containing(token.source, (token.line, token.column))
            if occurrence is None:
                continue
            by_file[token.source]["refs"].append({"node": occurrence["id"], "name": spelling_,
                "decl": decls_by_object.get(id(target)), "via": "transition" if "\\" in spelling_ else "atom"})
    if backend is not None and phase == "translate":
        def symbol(obj, name, kind):
            if id(obj) in decls_by_object:
                by_file[obj.node.source]["csym"].append({"decl": decls_by_object[id(obj)], "cName": name, "kind": kind})
        for method in program.methods:
            symbol(method, "call_" + backend.name(method), "call")
            symbol(method, "body_" + backend.name(method), "body")
        for group in backend.groups:
            symbol(group, "Frame_" + backend.name(group), "frameType")
            symbol(group, "frame_" + backend.name(group), "frame")
            for field in group.fields.values():
                symbol(field, "get_" + backend.name(group) + "_" + backend.field_name(field), "getter")
        for layout in program.c_layouts.values():
            symbol(layout.scope, layout.name, "nativeLayout")
        for item in program.c_tls.values():
            symbol(item, item.name, "nativeTls")
        for signature in backend.callback_signatures:
            symbol(signature, "invoke_callback_" + backend.name(signature), "nativeCallback")
    return {"format": "lmx-source-graph-1", "files": records,
            "coverage": "Retained source projection from graph._items; declarations from Program; references are successful analyzer/lowering resolutions; C names are published declarations of this Backend."}
