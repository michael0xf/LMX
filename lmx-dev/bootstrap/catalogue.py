"""Read-only export of the bootstrap's retained source graph and analysis facts.

The shape reader is graph._items, shared with GraphEmitter; no second parser or
source-word based binding rules are present here. Temporary row ids are positions
within an export, never TYPE ids or an alternative executable program.

Every os: branch is source. One analysis chooses one branch of each os: receiver,
so the nodes come from the full parse trees and the facts come from one analysis
per target. A fact is keyed by its source position and name: a fact that several
targets share is recorded once, and a call that resolves to a different method in
another target is recorded once for each target.

The via column of a reference:
  transition  a call of a method; decl is that method
  indirect    a call through a typed method reference; decl is the reference's signature
              when that signature is declared, otherwise none; never a target group
  door        a call of a C door or a builtin (c.*, sizeof, length, sys forms); no decl
  value       a method name used as a value, such as a formation (@method); decl is that method
  atom        any other resolved name (data or group)
  formed      a method whose reference is formed in analysed code or DATA (H16's set);
              the row sits on the method's declaration node and decl is that method

A declaration row keeps its declared TYPE in type, the one every consumer reads, and the TYPE of
the record it holds in record. The two are equal, except for a string pointer record: its record
is the description "string[n]" over the pointer (PORT.md, 8 December).
"""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from dataclasses import asdict
from typing import Any
from arrays import string_record_type
from graph import (GraphEmitter, _items, bound_head_layout, bound_head_write, bound_write_item,
                   deferred_initializer, folded_field_fact, simple_head_name, statement_item,
                   validate_bound_head_writes, written_body)
from model import Field, Scope, Signature, Type, binding_token
from syntax import BootstrapError, Expr, Statement, Token, bare, parse_source


def type_text(value: Type | None) -> str | None:
    if value is None:
        return None
    if value.kind == "pointer":
        return "@" + (type_text(value.target) if isinstance(value.target, Type) else "")
    if value.kind == "string":
        return "string" + "".join("[" + str(axis) + "]" for axis in value.extent) + str(type_text(value.target))
    if value.kind == "array":
        return "".join("[" + ("" if axis is None else str(axis)) + "]" for axis in value.extent) + str(type_text(value.target))
    if isinstance(value.target, Scope):
        return "\\".join(value.target.path)
    return value.kind + (":" + value.name if value.name else "")


def position(token: Token) -> tuple[str, int, int]:
    return (token.source, token.line, token.column)


def start_of(stmt: Statement | None) -> tuple[str, int, int] | None:
    return position(stmt.tokens[0]) if stmt is not None and stmt.tokens else None


WRITTEN_PATH = re.compile(r"[A-Za-z_][A-Za-z0-9_.\\]*")


def written_path(lines: list[str], token: Token) -> str:
    """The path spelled at a token of the source line, as the call head is written: names, dots and backslashes."""
    match = WRITTEN_PATH.match(lines[token.line - 1], token.column - 1)
    return match.group(0) if match else token.text


def expression_tokens(expr: Expr) -> list[Token]:
    """The distinct tokens written under an expression node, in source order."""
    found: dict[tuple[str, int, int], Token] = {}
    pending = [expr]
    while pending:
        node = pending.pop()
        if node.token is not None:
            found.setdefault(position(node.token), node.token)
        pending.extend(node.args)
    return [found[key] for key in sorted(found)]


def export_graph(sources, program=None, backend=None, trees=None, diagnostics=None, phase="syntax", programs=None):
    analyses = list(programs) if programs is not None else ([program] if program is not None else [])
    records = []
    node_by_start: dict = {}
    context_by_start: dict = {}
    children_by_parent: dict = {}
    node_ranges: dict = {}
    roots_by_file: dict = {}
    next_node = 0
    diagnostics = diagnostics or []
    if trees is None:
        trees = (analyses[0].source_statements if analyses else
                 {name: parse_source(text, name) for name, text in sources})
    lines_of = {name: text.split("\n") for name, text in sources}
    # Locate the already-bound occurrences by their retained source position.
    # Separate target analyses may have separate Statement identities; never
    # pretend differing bound shapes describe one shared physical graph.
    scopes_by_start = {}
    heads_by_start = {}
    field_nodes = {}
    probes = {}
    graph_result = getattr(backend, 'graph_result', None) if backend is not None and phase != 'syntax' else None
    if graph_result is not None:
        if (not graph_result.projection_available or program is None or graph_result.program is not program or graph_result.abi != program.abi
                or graph_result.target_os != program.target_os
                or any(item is not program for item in analyses)):
            raise BootstrapError('translation catalogue requires one matching graph result')
        hashes = {name: hashlib.sha256(text.encode('utf-8')).hexdigest() for name, text in sources}
        if hashes != graph_result.source_text_hashes:
            raise BootstrapError('translation catalogue source differs from graph result')
        # Project the completed physical rows; no Statement or _items traversal.
        staged = graph_result.nodes
        def physical(node_id):
            return staged[node_id - 1]
        child_ids = {}
        for row in graph_result.nodes:
            if row['parent'] is not None:
                child_ids.setdefault(row['parent'], []).append(row['id'])
        for children in child_ids.values():
            children.sort(key=lambda node_id: physical(node_id)['idx'])
            if len({physical(node_id)['idx'] for node_id in children}) != len(children):
                raise BootstrapError('translation graph has duplicate physical slot')
        ids = {}
        def project_node(node_id, parent, out):
            nonlocal next_node
            row = physical(node_id)
            if row.get('catalogue_error') is not None:
                raise row['catalogue_error']
            next_node += 1
            ids[node_id] = next_node
            start = row['start'] or (1, 1)
            end = row['end'] or start
            # The v1 storage vocabulary has two node kinds.  A typed record
            # is a physical leaf; keep its TYPE, value and source evidence.
            kind = {'structure': 'structure', 'leaf': 'leaf', 'record': 'leaf'}.get(row['kind'])
            if kind is None:
                raise BootstrapError('unsupported translation graph node kind')
            outrow = {'id': next_node, 'parent': parent, 'idx': row['idx'], 'kind': kind,
                      'head': row['head'], 'type': row['type'], 'value': row['value'],
                      'line': start[0], 'col': start[1], 'endLine': end[0], 'endCol': end[1],
                      'context': row['context']}
            out.append(outrow)
            node_ranges[next_node] = (row['file'], outrow)
            children_by_parent.setdefault(parent, []).append(outrow)
            for child in child_ids.get(node_id, ()):
                project_node(child, outrow['id'], out)
        for name, text in sources:
            rows = {'path': name, 'sha256': hashlib.sha256(text.encode('utf-8')).hexdigest(),
                    'phase': phase, 'nodes': [], 'decls': [], 'refs': [], 'csym': [],
                    'diagnostics': [dict(d) for d in diagnostics if d.get('file', d.get('source')) == name]}
            records.append(rows)
            root = graph_result.file_roots.get(name)
            if root is None:
                raise BootstrapError('translation graph has no source attribution')
            project_node(root, None, rows['nodes'])
            roots_by_file[name] = ids[root]
        node_by_start.update({key: ids[value] for key, value in graph_result.statement_nodes.items()})
        field_nodes.update({key: ids[value] for key, value in graph_result.field_nodes.items()})
    elif phase == 'translate' and program is not None and backend is not None:
        raise BootstrapError('translation catalogue needs a completed graph result')
    else:
        for item in analyses:
            validate_bound_head_writes(item)
            for scope in item.by_node.values():
                start = start_of(scope.node) if scope.node is not None else None
                if start is not None:
                    context_by_start[start] = "CODE" if scope.is_method else "DATA"
                    scopes_by_start.setdefault(start, scope)
            heads = {id(field.occurrence.owner): field.occurrence.owner for field in item.fields_by_occurrence.values()
                     if field.occurrence is not None}
            for owner, ordinal in (*item.data_head_writes, *item.code_head_writes):
                occurrences = item.head_fields_by_node.get(owner, ())
                occurrence = next((entry for entry in occurrences if entry.ordinal == ordinal), None)
                if occurrence is None:
                    raise BootstrapError("bound head write occurrence is not retained")
                heads[owner] = occurrence.owner
            for head in heads.values():
                layout = bound_head_layout(item, head)
                key = start_of(head)
                shape = tuple((position(binding_token(field)) if field is not None else position(occurrence.tokens[0]),
                               field.name if field is not None else None, place.field_slot,
                               None if field is not None else
                               position(binding_token(bound_head_write(item, (id(head), occurrence.ordinal))[0])))
                              for occurrence, field, place in layout)
                if key in heads_by_start and heads_by_start[key][1] != shape:
                    raise BootstrapError("target analyses disagree on TYPE-head graph layout", head.tokens[0])
                heads_by_start.setdefault(key, (head, shape, item, layout))
        for name, text in sources:
            nodes = []
            node_scopes = {}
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
                if item.kind == "folded":
                    return list(item.value.written)
                return [t for child in item.children for t in tokens_of(child)]
            def range_tokens(item):
                if isinstance(item.value, Token):
                    return [item.value]
                if item.kind == "folded":
                    return list(item.value.written)
                children = [t for child in item.children for t in range_tokens(child)]
                return [item.bounds[0], *children, item.bounds[1]] if item.bounds is not None else children
            def spelling(item):
                return "".join(t.text for t in tokens_of(item))
            def item_node(item, parent, idx, context):
                tokens = range_tokens(item)
                if item.kind == "folded":
                    value = str(item.value.value)
                    return add("leaf", parent, idx, head=value, type_="scalar:" + item.value.type.name, value=value,
                               tokens=tokens, context=context)
                if item.kind == "atom":
                    token = item.value
                    return add("leaf", parent, idx, type_=token.kind, value=token.text, tokens=tokens, context=context)
                head = spelling(item.children[0]) if item.kind == "Frame" and item.children else ""
                nid = add("structure", parent, idx, head, item.kind, tokens=tokens, context=context)
                for index, child in enumerate(item.children):
                    item_node(child, nid, index, context)
                return nid
            def statement(stmt, parent, idx, context):
                start = start_of(stmt)
                if start in context_by_start:
                    context = context_by_start[start]
                if start in heads_by_start:
                    head, _, analysis, layout = heads_by_start[start]
                    if [(t.text, position(t)) for t in stmt.tokens] != [(t.text, position(t)) for t in head.tokens]:
                        raise BootstrapError("catalogue TYPE head does not match bound source", stmt.tokens[0])
                    place = layout[0][2]
                    is_scope = start in scopes_by_start
                    if ((is_scope and (place.owner is not scopes_by_start[start] or place.container_slot is not None))
                            or (not is_scope and (node_scopes.get(parent) is not place.owner or place.container_slot != idx))):
                        raise BootstrapError("catalogue TYPE-head physical container mismatch", stmt.tokens[0])
                    # Use the same terminal admission as the actual graph writer.
                    # This is in-memory only; it never renders, compiles or executes C.
                    from compiler import Backend
                    if id(analysis) not in probes:
                        existing = backend if backend is not None and backend.program is analysis else None
                        probes[id(analysis)] = GraphEmitter(analysis, existing or Backend(analysis, analysis.abi))
                    probe = probes[id(analysis)]
                    deferred_fields = {}
                    for occurrence, field, _ in layout:
                        if field is None:
                            bound_write_item(analysis, occurrence)
                            continue
                        if not probe.terminal(field):
                            deferred = deferred_initializer(field)
                            if deferred is None:
                                raise BootstrapError("non-terminal TYPE field graph emission is not supported", occurrence.tokens[0])
                            deferred_fields[id(field)] = deferred
                    tokens = list(stmt.tokens)
                    for occurrence, _, _ in layout:
                        tokens.extend(occurrence.tokens)
                    nid = add("structure", parent, idx, head=simple_head_name(stmt), type_="Structure",
                              tokens=tokens, context=context)
                    node_by_start[start] = nid
                    if is_scope:
                        node_scopes[nid] = place.owner
                    for occurrence, field, place in layout:
                        if field is None:
                            item_node(bound_write_item(analysis, occurrence), nid, place.field_slot, context)
                            continue
                        token = binding_token(field)
                        deferred = deferred_fields.get(id(field))
                        if deferred is not None:
                            fid = add("structure", nid, field.physical_place.field_slot, head=field.name,
                                      type_="Structure", tokens=occurrence.tokens, context=context)
                            operator, rhs_items = deferred
                            add("leaf", fid, 0, type_=operator.kind, value=operator.text,
                                tokens=(operator,), context=context)
                            for index, rhs_item in enumerate(rhs_items, 1):
                                item_node(rhs_item, fid, index, context)
                            field_nodes[position(token)] = fid
                            continue
                        value = None
                        if field.init is not None:
                            literal = bare(field.init)
                            folded = folded_field_fact(field)
                            if folded is not None:
                                value = str(folded.value)
                            elif literal.kind == "unary" and literal.value == "-":
                                value = "-" + bare(literal.args[0]).value
                            elif literal.kind in ("number", "char", "string"):
                                value = literal.value
                            else:
                                raise BootstrapError("catalogue terminal value projection is not supported", literal.token)
                        fid = add("leaf", nid, field.physical_place.field_slot, head=field.name,
                                  type_=type_text(field.type), value=value, tokens=occurrence.tokens, context=context)
                        field_nodes[position(token)] = fid
                    return nid
                if start in scopes_by_start:
                    scope = scopes_by_start[start]
                    nid = add("structure", parent, idx, head=scope.name, type_="Structure",
                              tokens=gather_tokens([stmt]), context=context)
                    node_by_start[start] = nid
                    node_scopes[nid] = scope
                    for index, child in enumerate(written_body(stmt)):
                        statement(child, nid, index, context)
                    return nid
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
                    nid = item_node(statement_item(stmt, fields), parent, idx, context)
                if start is not None:
                    node_by_start[start] = nid
                return nid
            def gather_tokens(statements):
                return [token for stmt in statements for token in [*stmt.tokens, *gather_tokens(stmt.children)]]
            root = add("structure", None, 0, type_="Structure", tokens=gather_tokens(trees[name]))
            roots_by_file[name] = root
            for index, stmt in enumerate(trees[name]):
                statement(stmt, root, index, None)
    by_file = {row["path"]: row for row in records}

    def containing(source, where):
        root_id = roots_by_file.get(source)
        if root_id is None:
            return None
        pending = [node_ranges[root_id][1]]
        candidates = []
        while pending:
            row = pending.pop()
            if (row["line"], row["col"]) <= where < (row["endLine"], row["endCol"]):
                candidates.append(row)
                pending.extend(children_by_parent.get(row["id"], ()))
        return min(candidates, key=lambda row: (row["endLine"]-row["line"], row["endCol"]-row["col"], row["kind"] != "leaf")) if candidates else None

    state = {"decls": {}, "rows": {}, "source": {}, "refs": set(), "counts": Counter()}

    def declare(obj):
        token = binding_token(obj) if isinstance(obj, Field) and obj.occurrence is not None else None
        start = position(token) if token is not None else start_of(obj.node) if getattr(obj, "node", None) is not None else None
        node = field_nodes.get(start) if token is not None else node_by_start.get(start)
        if start is None or node is None:
            return None
        owner = obj.parent if isinstance(obj, Scope) else obj.scope
        name = "\\".join(obj.path) if isinstance(obj, Scope) else "\\".join((*owner.path, obj.name))
        key = (name, *start)
        if key not in state["decls"]:
            row = {"id": len(state["rows"]) + 1, "node": node, "name": name,
                   "type": type_text(obj.type) if isinstance(obj, Field) else "signature" if isinstance(obj, Signature) else "Structure",
                   "record": type_text(string_record_type(obj, obj.scope.program.abi)) if isinstance(obj, Field) else None,
                   "scope": node_by_start.get(start_of(owner.node)) if owner is not None and owner.node is not None else None,
                   "role": ("method" if obj.is_method else "group") if isinstance(obj, Scope) else ("CODE" if owner.is_method else "DATA")}
            state["decls"][key] = row["id"]
            state["rows"][row["id"]] = row
            state["source"][row["id"]] = start[0]
            by_file[start[0]]["decls"].append(row)
        return state["decls"][key]

    def reference(token, spelling_text, via, decl):
        if token.source not in by_file:
            return
        key = (position(token), spelling_text, via, decl)
        if key in state["refs"]:
            return
        occurrence = containing(token.source, (token.line, token.column))
        if occurrence is None:
            state["counts"]["unlocated"] += 1
            return
        state["refs"].add(key)
        by_file[token.source]["refs"].append({"node": occurrence["id"], "name": spelling_text, "decl": decl, "via": via})
        state["counts"][via] += 1

    def formed(decl):
        key = ("formed", decl)
        if key in state["refs"]:
            return
        state["refs"].add(key)
        row = state["rows"][decl]
        by_file[state["source"][decl]]["refs"].append({"node": row["node"], "name": row["name"], "decl": decl, "via": "formed"})
        state["counts"]["formed"] += 1

    local_maps = []
    for item in analyses:
        local = {}
        for obj in [*item.scopes, *item.all_fields(), *item.signatures.values()]:
            decl = declare(obj)
            if decl is not None:
                local[id(obj)] = decl
        local_maps.append(local)
        signatures_by_data: dict = {}
        for signature in item.signatures.values():
            signatures_by_data.setdefault(id(signature.data), []).append(signature)
        for scope in item.formed:
            decl = local.get(id(scope))
            if decl is None:
                state["counts"]["formed_without_decl"] += 1
            else:
                formed(decl)
        spans: dict = {}
        for node, result in list(item.results.values()):
            if node.kind != "call" or not node.args:
                continue
            callee = getattr(result, "callee", None)
            if callee is not None and callee.kind == "operator":
                continue
            state["counts"]["calls"] += 1
            tokens = expression_tokens(node.args[0])
            if callee is None or not tokens:
                state["counts"]["unresolved_calls"] += 1
                continue
            head = tokens[0]
            spelling_text = written_path(lines_of[head.source], head)
            if callee.kind == "method":
                via, decl = "transition", local.get(id(callee.scope))
                if decl is None:
                    state["counts"]["transition_without_decl"] += 1
            elif callee.kind == "reference":
                candidates = signatures_by_data.get(id(callee.scope), [])
                via = "indirect"
                decl = local.get(id(candidates[0])) if len(candidates) == 1 else None
                if decl is None:
                    state["counts"]["indirect_without_signature"] += 1
            elif callee.kind == "door":
                via, decl = "door", None
            else:
                state["counts"]["unresolved_calls"] += 1
                continue
            reference(head, spelling_text, via, decl)
            spans.setdefault((head.source, head.line), []).append((head.column, head.column + len(spelling_text), spelling_text))
        for token, spelling_text, target in item.resolutions:
            if any(start <= token.column < end and spelling_text == text
                   for start, end, text in spans.get((token.source, token.line), ())):
                continue
            is_method = isinstance(target, Scope) and target.is_method
            reference(token, spelling_text, "value" if is_method else "atom", local.get(id(target)))

    primary = next((index for index, item in enumerate(analyses) if item is program), None)
    if backend is not None and phase == "translate" and primary is not None:
        local = local_maps[primary]

        def symbol(obj, name, kind):
            decl = local.get(id(obj))
            if decl is not None:
                by_file[state["source"][decl]]["csym"].append({"decl": decl, "cName": name, "kind": kind})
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
    coverage = ("Completed primary translation graph with source attribution; declarations, calls and references "
                "from its analysis, keyed by source position; C names are published declarations of this Backend."
                if graph_result is not None else
                "Retained source projection from graph._items of every os: branch; declarations, calls and references "
                "from one analysis per target, keyed by source position; C names are published declarations of this Backend.")
    result = {"format": "lmx-source-graph-1", "files": records, "analysis": {"targets": len(analyses), **state["counts"]},
              "coverage": coverage}
    if graph_result is not None:
        from graph_provenance import target_coverage
        result['targetCoverage'] = target_coverage(graph_result, phase)
    return result
