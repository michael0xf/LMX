import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-dense-array-literals-v2"
tree = job / "tree-explicit-call-preflight-v4"
relative = "src/l2src/lmx_graph_run.lm2"
before = (base / relative).read_bytes()
source = before.decode("utf-8")


def edit(old, new):
    global source
    assert source.count(old) == 1, old[:90]
    source = source.replace(old, new)


edit(r"""# Find the local Structure literal reaching a call. Walk back from the actual
""", r"""# The written address prefix is part of the operand, not part of its name.
fn: lmx_graph_call_address_source (c.LmxGraph@: g; @: raw) @
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: written (cast: (c.Lmx@) lmx_graph_ungroup(g, raw))
    if: c.lmx_graph_kind(g, written) != 4 || c.lmx_graph_name_of(g, written) != 0 || c.lmx_graph_count(written) != 2U
        return: 0
    if: c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, written, 0U)) != state\w_at
        return: 0
    return: lmx_graph_ungroup(g, c.lmx_graph_get_in(g, written, 1U))
end: lmx_graph_call_address_source

# Find the local Structure reference reaching a call. Walk back from the actual
""")
edit(r"""                if: lmx_graph_written_group(g, value) = 0 || lmx_graph_group_composes(g, value) != 0
                    return: 0
                if: c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) prior), 0U)) = name
                    return: value
                continue
""", r"""                if: lmx_graph_written_group(g, value) = 0 || lmx_graph_group_composes(g, value) != 0
                    value := lmx_graph_call_address_source(g, value)
                    if: value = 0
                        return: 0
                    value := lmx_graph_call_written_head(g, body, (cast: (c.Lmx@) prior), value, entry_graph)
                    if: value = 0
                        return: 0
                ---
                if: c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) prior), 0U)) = name
                    return: value
                continue
""")
edit(r"""    if: head = state\w_at
        return: (cast: (int) (lmx_graph_call_pointer_literal(g, raw, c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U))) != 0))
    return: lmx_graph_call_passive_path(g, body, use, raw)
""", r"""    if: head = state\w_at
        c.Lmx@: place (cast: (c.Lmx@) raw)
        if: lmx_graph_call_pointer_literal(g, raw, c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, place, 0U))) != 0
            return: 1
        if: c.lmx_graph_count(place) = 2U && c.lmx_graph_declaration_name(g, raw) != 0
            @: source void lmx_graph_call_address_source(g, c.lmx_graph_get_in(g, place, 1U))
            if: source != 0
                return: (cast: (int) (lmx_graph_call_written_head(g, body, place, source, 1) != 0))
            ---
        ---
        return: 0
    return: lmx_graph_call_passive_path(g, body, use, raw)
""")
edit(r"""fn: lmx_graph_preflight_scope (c.LmxGraph@: g; c.Lmx@: code;""", r"""# Discover a launch target using the same formal names as execution. Only an
# unchanged graph and passive operands justify following it during compilation.
fn: lmx_graph_preflight_launch (c.LmxGraph@: g; c.Lmx@: body; c.Lmx@: scope; char@: head; c.Lmx@: expression; c.Lmx@@: called) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    size_t: count c.lmx_graph_count(expression)
    size_t: i 0U
    char@@: formals 0
    c.Lmx@: chosen 0
    c.Lmx@: opened 0
    @: raw void 0
    @: source void 0
    int: status 0
    called[0] := 0
    if: lmx_graph_call_unchanged(g, body, expression, 0) = 0
        return: 0
    formals := (cast: (char@@) c.calloc(count + 1U, sizeof(char@)))
    if: formals = 0
        return: 4
    status := lmx_graph_launch_formals(g, head, expression, formals)
    while: status = 0 && i < count
        raw := lmx_graph_launch_actual(g, expression, i)
        if: formals[i] = state\w_code
            if: count = 1U && raw = c.lmx_graph_get_in(g, expression, i) && lmx_graph_actual_pure(g, expression, i) = 0
                break
            source := lmx_graph_call_address_source(g, raw)
            if: source = 0
                source := lmx_graph_ungroup(g, raw)
            ---
            chosen := (cast: (c.Lmx@) lmx_graph_call_written_head(g, body, expression, source, 1))
        else:
            while: lmx_graph_grouped_name(g, raw) != 0
                raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)
            ---
            if: lmx_graph_written_group(g, raw) = 0 && lmx_graph_call_passive_operand(g, body, expression, raw) = 0
                break
        ---
        i := i + 1U
    ---
    c.free((cast: (@) formals))
    if: status = 4
        return: status
    if: status != 0 || i != count || chosen = 0
        return: 0
    if: count = 1U && raw = c.lmx_graph_get_in(g, expression, 0U) && lmx_graph_receiver_opened(g, scope, head, chosen, @ opened) != 0
        return: 0
    called[0] := chosen
    return: 0
end: lmx_graph_preflight_launch

fn: lmx_graph_preflight_scope (c.LmxGraph@: g; c.Lmx@: code;""")
edit(r"""                if: head_expr != 0
                    called := (cast: (c.Lmx@) lmx_graph_call_written_head(g, body, current, head_expr, entry_graph))
                char@: called_head c.lmx_graph_name_of(g, (cast: (@) called))
""", r"""                if: head_expr != 0
                    called := (cast: (c.Lmx@) lmx_graph_call_written_head(g, body, current, head_expr, entry_graph))
                if: head = state\w_call && entry_graph != 0
                    status := lmx_graph_preflight_launch(g, body, (cast: (c.Lmx@) frame\lexical_scope), head, actuals, @ called)
                    if: status != 0
                        break
                    stable := (cast: (int) (called != 0))
                ---
                char@: called_head c.lmx_graph_name_of(g, (cast: (@) called))
""")

edit(
    "char@: name; int: entry_graph) @\n    c.LmxGraphState@: state",
    "char@: name; int: entry_graph; int: passive_prefix) @\n    c.LmxGraphState@: state",
)
edit(r"""                if: lmx_graph_written_group(g, value) = 0 || lmx_graph_group_composes(g, value) != 0
                    value := lmx_graph_call_address_source(g, value)
                    if: value = 0
                        return: 0
                    value := lmx_graph_call_written_head(g, body, (cast: (c.Lmx@) prior), value, entry_graph)
                    if: value = 0
                        return: 0
                ---
                if: c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) prior), 0U)) = name
                    return: value
                continue
""", r"""                char@: declared c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) prior), 0U))
                if: lmx_graph_written_group(g, value) = 0 || lmx_graph_group_composes(g, value) != 0
                    value := lmx_graph_call_address_source(g, value)
                    if: value = 0
                        return: 0
                    if: declared != name
                        if: passive_prefix = 0
                            return: 0
                        continue
                    ---
                    return: lmx_graph_call_written_head(g, body, (cast: (c.Lmx@) prior), value, entry_graph, passive_prefix)
                ---
                if: declared = name
                    return: value
                continue
""")
edit(r"""# Follow a source-proved head without opening a declaration or evaluating a step.
fn: lmx_graph_call_written_head (c.LmxGraph@: g; c.Lmx@: body; c.Lmx@: use; @: raw; int: entry_graph) @
""", r"""# Follow a source-proved head without opening a declaration or evaluating a step.
# A caller verifying the entire prefix for effects can skip unrelated address
# initializers here. Follow only the initializer that provided the name.
fn: lmx_graph_call_written_head (c.LmxGraph@: g; c.Lmx@: body; c.Lmx@: use; @: raw; int: entry_graph; int: passive_prefix) @
""")
edit("lmx_graph_call_literal(g, body, use, name, entry_graph)", "lmx_graph_call_literal(g, body, use, name, entry_graph, passive_prefix)")
edit("lmx_graph_get_in(g, path, 0U), entry_graph)", "lmx_graph_get_in(g, path, 0U), entry_graph, passive_prefix)")
edit("(cast: (c.Lmx@) raw), model_operand, 1)", "(cast: (c.Lmx@) raw), model_operand, 1, 0)")
edit("(cast: (c.Lmx@) raw), value_operand, 1)", "(cast: (c.Lmx@) raw), value_operand, 1, 0)")
edit("lmx_graph_call_written_head(g, body, place, source, 1)", "lmx_graph_call_written_head(g, body, place, source, 1, 1)")
edit("lmx_graph_call_written_head(g, body, expression, source, 1)", "lmx_graph_call_written_head(g, body, expression, source, 1, 1)")
edit("lmx_graph_call_written_head(g, body, current, head_expr, entry_graph)", "lmx_graph_call_written_head(g, body, current, head_expr, entry_graph, stable)")

edit(
    "fn: lmx_graph_call_declared_structure (c.LmxGraph@: g; c.Lmx@: body; char@: name) @",
    "fn: lmx_graph_call_declared_structure (c.LmxGraph@: g; c.Lmx@: body; char@: name; int: address) @",
)
edit(r"""    if: c.lmx_graph_kind(g, value) != 4
        return: lmx_graph_call_pointer_literal(g, value, name)
""", r"""    if: c.lmx_graph_kind(g, value) != 4
        if: address != 0
            return: 0
        return: lmx_graph_call_pointer_literal(g, value, name)
""")
edit("lmx_graph_call_declared_structure(g, body, word)", "lmx_graph_call_declared_structure(g, body, word, 0)")
edit("lmx_graph_call_declared_structure(g, body, name)", "lmx_graph_call_declared_structure(g, body, name, address)")
edit(
    "char@: name; int: entry_graph; int: passive_prefix) @",
    "char@: name; int: entry_graph; int: passive_prefix; int: address) @",
)
edit(r"""                if: lmx_graph_written_group(g, value) = 0 || lmx_graph_group_composes(g, value) != 0
                    value := lmx_graph_call_address_source(g, value)
""", r"""                if: declared = name && address != 0
                    return: 0
                if: lmx_graph_written_group(g, value) = 0 || lmx_graph_group_composes(g, value) != 0
                    value := lmx_graph_call_address_source(g, value)
""")
edit(r"""            if: level != 0 && head = name
                return: lmx_graph_call_pointer_literal(g, prior, name)
""", r"""            if: level != 0 && head = name
                if: address != 0
                    return: 0
                return: lmx_graph_call_pointer_literal(g, prior, name)
            if: level != 0 && address != 0 && c.lmx_graph_declaration_name(g, prior) = name
                return: 0
""")
edit(r"""                        # Continue the backward search for the right-hand name at the assignment.
""", r"""                        if: address != 0
                            return: 0
                        # Continue the backward search for the right-hand name at the assignment.
""")
edit(
    "@: raw; int: entry_graph; int: passive_prefix) @",
    "@: raw; int: entry_graph; int: passive_prefix; int: address) @",
)
edit("lmx_graph_call_literal(g, body, use, name, entry_graph, passive_prefix)", "lmx_graph_call_literal(g, body, use, name, entry_graph, passive_prefix, address)")
edit("prior), value, entry_graph, passive_prefix)", "prior), value, entry_graph, passive_prefix, 1)")
edit("path, 0U), entry_graph, passive_prefix)", "path, 0U), entry_graph, passive_prefix, 0)")
edit("lmx_graph_call_written_head(g, body, place, source, 1, 1)", "lmx_graph_call_written_head(g, body, place, source, 1, 1, 1)")
edit("lmx_graph_call_written_head(g, body, current, head_expr, entry_graph, stable)", "lmx_graph_call_written_head(g, body, current, head_expr, entry_graph, stable, 0)")
edit("model_operand, 1, 0)", "model_operand, 1, 0, 0)")
edit("value_operand, 1, 0)", "value_operand, 1, 0, 0)")
edit(r"""            source := lmx_graph_call_address_source(g, raw)
            if: source = 0
                source := lmx_graph_ungroup(g, raw)
            ---
            chosen := (cast: (c.Lmx@) lmx_graph_call_written_head(g, body, expression, source, 1, 1))
""", r"""            source := lmx_graph_call_address_source(g, raw)
            int: address (cast: (int) (source != 0))
            if: source = 0
                source := lmx_graph_ungroup(g, raw)
            ---
            chosen := (cast: (c.Lmx@) lmx_graph_call_written_head(g, body, expression, source, 1, 1, address))
""")

shutil.copytree(base, tree)
after = source.encode("utf-8")
(tree / relative).write_bytes(after)
manifest = (base / "inputs.sha256").read_bytes()
old_entry = f"{hashlib.sha256(before).hexdigest()}  {relative}\n".encode()
new_entry = f"{hashlib.sha256(after).hexdigest()}  {relative}\n".encode()
assert manifest.count(old_entry) == 1
(tree / "inputs.sha256").write_bytes(manifest.replace(old_entry, new_entry))
