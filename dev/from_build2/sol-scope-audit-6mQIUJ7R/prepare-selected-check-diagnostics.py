from pathlib import Path
import difflib
import re


job = Path(__file__).resolve().parent
relative = "src/l2src/lmx_graph_run.lm2"
baseline = (job / "tree-explicit-call-preflight-v4" / relative).read_text(encoding="utf-8")
source = baseline


def edit(old, new):
    global source
    assert source.count(old) == 1, old[:100]
    source = source.replace(old, new)


edit(
    "lmx_graph_level_name (c.LmxCopyMap@: names; char@: name; @: holder) int",
    "lmx_graph_level_name (c.LmxCopyMap@: names; char@: name; @: holder; char@@: duplicate) int",
)
edit(r"""    if: c.lmx_copy_map_get(names, (cast: (@) name)) != 0
        c.fprintf(c.stderr, "graph: a second declaration of the variable '%s' on one level\n", name)
        return: 2
""", r"""    if: c.lmx_copy_map_get(names, (cast: (@) name)) != 0
        if: duplicate = 0
            c.fprintf(c.stderr, "graph: a second declaration of the variable '%s' on one level\n", name)
        else:
            duplicate[0] := name
        ---
        return: 2
""")
edit(
    "lmx_graph_operand_declarations (c.LmxGraph@: g; @: raw; c.LmxCopyMap@: names) int",
    "lmx_graph_operand_declarations (c.LmxGraph@: g; @: raw; c.LmxCopyMap@: names; char@@: duplicate) int",
)
edit(
    "lmx_graph_statement_declarations (c.LmxGraph@: g; @: raw; c.LmxCopyMap@: names) int",
    "lmx_graph_statement_declarations (c.LmxGraph@: g; @: raw; c.LmxCopyMap@: names; char@@: duplicate) int",
)
edit("lmx_graph_level_names (c.LmxGraph@: g; c.Lmx@: data; int: code) int",
     "lmx_graph_level_names (c.LmxGraph@: g; c.Lmx@: data; int: code; char@@: duplicate) int")

for function, old_last, count in (
    ("level_name", "raw", 2),
    ("operand_declarations", "names", 10),
    ("statement_declarations", "@ names", 1),
):
    pattern = rf"(\blmx_graph_{function}\([^'\n]*, {re.escape(old_last)})\)"
    source, replaced = re.subn(pattern, r"\1, duplicate)", source)
    assert replaced == count, (function, replaced)
edit(
    "lmx_graph_level_name(@ names, (cast: (char@) input\\name), (cast: (@) input\\holder))",
    "lmx_graph_level_name(@ names, (cast: (char@) input\\name), (cast: (@) input\\holder), duplicate)",
)
edit("lmx_graph_level_names(g, data, 0)", "lmx_graph_level_names(g, data, 0, 0)")
edit(r"""fn: lmx_graph_call_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body) int
    c.Lmx@@: levels 0
""", r"""fn: lmx_graph_check_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body; char@@: duplicate) int
    c.Lmx@@: levels 0
""")
edit(r"""    if: data != 0 && data != body
        status := lmx_graph_received_names(g, data)
""", r"""    if: data != 0 && data != body
        status := lmx_graph_level_names(g, data, 0, duplicate)
""")
edit("lmx_graph_level_names(g, level, 1)", "lmx_graph_level_names(g, level, 1, duplicate)")
edit("end: lmx_graph_call_levels", r"""end: lmx_graph_check_levels

fn: lmx_graph_call_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body) int
    return: lmx_graph_check_levels(g, data, body, 0)
end: lmx_graph_call_levels""")
edit(
    "lmx_graph_compile_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body; c.Lmx@@@: methods; size_t@: method_count) int",
    "lmx_graph_compile_from (c.LmxGraph@: g; c.Lmx@: entry_code; c.Lmx@: data; c.Lmx@: body; c.Lmx@@@: methods; size_t@: method_count; char@@: duplicate) int",
)
edit("c.Lmx@: callee body\n", "c.Lmx@: callee entry_code\n")
edit("lmx_graph_call_levels(g, data, body)\n        if: status = 0\n            status := lmx_graph_preflight_scope",
     "lmx_graph_check_levels(g, data, body, duplicate)\n        if: status = 0\n            status := lmx_graph_preflight_scope")
edit("end: lmx_graph_compile_levels", r"""end: lmx_graph_compile_from

fn: lmx_graph_compile_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body; c.Lmx@@@: methods; size_t@: method_count) int
    return: lmx_graph_compile_from(g, body, data, body, methods, method_count, 0)
end: lmx_graph_compile_levels""")

scratch = job / "selected-check-diagnostics"
scratch.mkdir(exist_ok=True)
(scratch / Path(relative).name).write_text(source, encoding="utf-8", newline="\n")
patch = difflib.unified_diff(baseline.splitlines(keepends=True), source.splitlines(keepends=True), f"a/{relative}", f"b/{relative}")
(scratch / "diagnostic-flow.patch").write_text("".join(patch), encoding="utf-8", newline="\n")
