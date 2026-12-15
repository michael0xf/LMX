from pathlib import Path

root = Path(__file__).resolve().parent / "overlay-fn-admission-probe/src/l2src"


def edit(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


def replace_in(text, name, old, new):
    start = text.index("fn: " + name + " ")
    stop = text.index("end: " + name, start)
    return text[:start] + edit(text[start:stop], old, new) + text[stop:]


runtime = root / "lmx_graph_run.lm2"
s = runtime.read_text(encoding="utf-8")
s = replace_in(s, "lmx_graph_space_declare",
    "        status := lmx_graph_receiver_make(g, decl, form, values, @ made, @ name)\n",
    "        status := lmx_graph_receiver_make(g, decl, form, values, @ made, @ name)\n"
    "        if: status = 5 && lmx_graph_fn_declaration_check(g, scope, decl) = 5\n"
    "            status := -2\n"
    "        ---\n")
s = replace_in(s, "lmx_graph_fn_apply",
    "    if: lmx_graph_fn_written(g, decl) != 0\n        return: 0\n",
    "    if: lmx_graph_fn_written(g, decl) != 0\n"
    "        if: lmx_graph_binding_method(g, scope, (cast: (@) decl)) != 0\n"
    "            return: 0\n"
    "        status := lmx_graph_fn_declaration_check(g, scope, decl)\n"
    "        if: status > 0\n"
    "            return: status\n"
    "        ---\n"
    "    ---\n")
s = edit(s,
    "            if: lmx_graph_fn_written(g, statement) = 0\n                status := lmx_graph_fn_apply(g, body, i)\n            ---\n",
    "            status := lmx_graph_fn_apply(g, body, i)\n")
s = edit(s,
    "    out[0] := (cast: (@) made)\n    return: 0\n\nfn: lmx_graph_binding_read ",
    "    # A written receiver that could not be constructed still has its graph record.\n"
    "    if: made = 0 && prepare != 0 && lmx_graph_fn_written(g, (cast: (c.Lmx@) raw)) != 0\n"
    "        out[0] := raw\n"
    "    else:\n"
    "        out[0] := (cast: (@) made)\n"
    "    ---\n"
    "    return: 0\n\nfn: lmx_graph_binding_read ")
s = replace_in(s, "lmx_graph_preflight_written",
    "    if: made = 0 || c.lmx_graph_space_find(g, owner, name) != (cast: (@) made)\n        return: 0\n",
    "    if: c.lmx_graph_space_find(g, owner, name) != (cast: (@) made)\n"
    "        return: 0\n"
    "    if: made = 0 && lmx_graph_fn_decl_name(g, (cast: (c.Lmx@) raw)) = name\n"
    "        return: (cast: (c.Lmx@) raw)\n")
s = replace_in(s, "lmx_graph_call_declared_structure",
    "    if: owner = 0 || slot >= c.lmx_graph_count(owner) || c.lmx_graph_kind(g, value) != 4 || c.lmx_graph_get_in(g, owner, slot) != value\n        return: 0\n",
    "    if: owner = 0 || slot >= c.lmx_graph_count(owner) || c.lmx_graph_get_in(g, owner, slot) != value\n"
    "        return: 0\n"
    "    if: c.lmx_graph_kind(g, value) != 4\n"
    "        return: lmx_graph_call_pointer_literal(g, value, name)\n")
s = replace_in(s, "lmx_graph_call_written_head",
    "        return: (cast: (@) lmx_graph_binding_method(g, (cast: (c.Lmx@) owner), selected))\n",
    "        c.Lmx@: made lmx_graph_binding_method(g, (cast: (c.Lmx@) owner), selected)\n"
    "        if: made != 0\n"
    "            return: (cast: (@) made)\n"
    "        return: (cast: (@) selected)\n")
s = replace_in(s, "lmx_graph_preflight_scope",
    "        if: head = state\\w_fn || head = state\\w_sub || head = state\\w_fm\n            continue\n        role := lmx_graph_code_body",
    "        if: head = state\\w_fn || head = state\\w_sub\n"
    "            if: entry_graph != 0 && lmx_graph_call_unchanged(g, body, current, 0) != 0\n"
    "                int: check lmx_graph_fn_declaration_check(g, (cast: (c.Lmx@) current\\parent), current)\n"
    "                if: check > 0\n"
    "                    status := check\n"
    "                ---\n"
    "            ---\n"
    "            continue\n"
    "        if: head = state\\w_fm\n"
    "            continue\n"
    "        role := lmx_graph_code_body")
s = replace_in(s, "lmx_graph_preflight_scope",
    "                if: called != 0\n                    if: stable != 0\n",
    "                char@: called_head c.lmx_graph_name_of(g, (cast: (@) called))\n"
    "                if: called != 0 && c.lmx_graph_method(g, called) = 0 && (called_head = state\\w_fn || called_head = state\\w_sub)\n"
    "                    if: stable != 0\n"
    "                        int: check lmx_graph_fn_declaration_check(g, (cast: (c.Lmx@) called\\parent), called)\n"
    "                        if: check > 0\n"
    "                            status := check\n"
    "                            break\n"
    "                        ---\n"
    "                    ---\n"
    "                    called := 0\n"
    "                    target := 0\n"
    "                ---\n"
    "                if: called != 0\n"
    "                    if: stable != 0\n")
s = replace_in(s, "lmx_graph_invoke_selected",
    "    # data 0 is a launch without DATA, as the root is",
    "    char@: code_head c.lmx_graph_name_of(g, (cast: (@) code))\n"
    "    if: c.lmx_graph_method(g, code) = 0 && (code_head = state\\w_fn || code_head = state\\w_sub)\n"
    "        return: 5\n"
    "    # data 0 is a launch without DATA, as the root is")
runtime.write_text(s, encoding="utf-8", newline="\n")

emitter = root / "l2_graph_tool.lm2"
s = emitter.read_text(encoding="utf-8")
s = edit(s, "            if: c.lmx_graph_fn_written(g, statement) = 0\n", "            if: c.lmx_graph_fn_written(g, statement) = 0 || c.lmx_graph_binding_method(g, body, (cast: (@) statement)) = 0\n")
emitter.write_text(s, encoding="utf-8", newline="\n")
