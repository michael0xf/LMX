"""SOL-SONNET-COMPILE-RUNTIME-LINK-20261204-11: one reception of a computed graph address for the sys operations.

Copies the two s5 sources of the checkout into work/ (beside this script), edits the copies and writes sys.patch with
paths relative to the repository root. The checkout is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_sys.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-sys-compile-sonnet"
RUN = "dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2"
TOOL = "dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2"
base = {name: (ROOT / name).read_bytes().decode("utf-8") for name in (RUN, TOOL)}
text = dict(base)


def edit(name, old, new):
    eol = "\r\n" if "\r\n" in text[name] else "\n"
    old, new = old.replace("~", chr(92)).replace("\n", eol), new.replace("~", chr(92)).replace("\n", eol)
    found = text[name].count(old)
    if found != 1:
        raise SystemExit("%s: expected one %r, found %d" % (name, old[:90], found))
    text[name] = text[name].replace(old, new)


# ---- 1. the call-level walk takes its entry callee apart from the entry body, so that a method can be the target ------
edit(RUN, """fn: lmx_graph_compile_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body; c.Lmx@@@: methods; size_t@: method_count) int
    size_t: method_capacity 0U
    c.Lmx@@: calls 0
    c.Lmx@@: unchanged 0
    c.Lmx@: callee body
""", """fn: lmx_graph_compile_from (c.LmxGraph@: g; c.Lmx@: entry_callee; c.Lmx@: data; c.Lmx@: body; c.Lmx@@@: methods; size_t@: method_count) int
    size_t: method_capacity 0U
    c.Lmx@@: calls 0
    c.Lmx@@: unchanged 0
    c.Lmx@: callee entry_callee
""")
edit(RUN, """    c.free((cast: (@) calls))
    c.free((cast: (@) unchanged))
    return: status
end: lmx_graph_compile_levels
""", """    c.free((cast: (@) calls))
    c.free((cast: (@) unchanged))
    return: status
end: lmx_graph_compile_from

fn: lmx_graph_compile_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body; c.Lmx@@@: methods; size_t@: method_count) int
    return: lmx_graph_compile_from(g, body, data, body, methods, method_count)
end: lmx_graph_compile_levels

# The one Structure a system operation over a graph address receives: exactly one written operand, read as a call head
# or a pointer formal reads an address (lmx_graph_read_received_value, contract 2) and followed to its target
# (lmx_graph_target). `@S` and a variable holding that address give the same Structure. Nothing of S runs. 0 and the
# Structure in out; 5 another count of actuals; 3 no address; 8 an address that is not a Structure.
fn: lmx_graph_system_target (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: args; c.Lmx@@: out) int
    @: raw void 0
    @: target void 0
    int: status 0
    if: out = 0
        return: 4
    out[0] := 0
    if: c.lmx_graph_count(args) != 1U
        return: 5
    status := lmx_graph_read_received_value(g, scope, c.lmx_graph_get_in(g, args, 0U), 2, @ raw)
    if: status != 0
        return: status
    if: raw = 0
        return: 3
    target := c.lmx_graph_target(g, raw)
    if: target = 0
        return: 3
    if: c.lmx_graph_kind(g, target) != 4
        return: 8
    out[0] := (cast: (c.Lmx@) target)
    return: 0
end: lmx_graph_system_target

# The static check of calls the explicit preflight does, started at target: a Structure, or a method with its own data
# and code, as the walk takes every callee it finds. Nothing of target runs. found takes the check's answer (0, no
# refusal); its diagnostics are written where the preflight writes them. 0, or 1/4/5 when the check cannot be made.
fn: lmx_graph_system_check (c.LmxGraph@: g; c.Lmx@: target; int@: found) int
    c.Lmx@: body target
    c.Lmx@: data (cast: (c.Lmx@) target~parent)
    int: opened 0
    int: status 0
    if: c.lmx_graph_method(g, target) != 0
        body := c.lmx_graph_method_code(g, target)
        data := c.lmx_graph_method_data(g, target)
    status := lmx_graph_space_open(g, body, @ opened)
    if: status != 0
        return: status
    status := lmx_graph_compile_from(g, target, data, body, 0, 0)
    lmx_graph_space_close(g, opened)
    if: status = 4
        return: 4
    found[0] := status
    return: 0
end: lmx_graph_system_check
""")

# ---- 2. sys~check in the interpreter, beside sys~priority ------------------------------------------------------------
edit(RUN, """        return: c.lmx_expr_make_int(priority, out)
    ---
    if: name != 0
        status := lmx_graph_eval_selected(g, scope, name, args, want_result, out)
""", """        return: c.lmx_expr_make_int(priority, out)
    ---
    if: lmx_graph_sys_member(g, head) = c.lmx_graph_intern("check", 5U)
        c.Lmx@: checked 0
        int: found 0
        status := lmx_graph_system_target(g, scope, args, @ checked)
        if: status = 0
            status := lmx_graph_system_check(g, checked, @ found)
        if: status != 0 || want_result = 0
            return: status
        return: c.lmx_expr_make_int(found, out)
    ---
    if: name != 0
        status := lmx_graph_eval_selected(g, scope, name, args, want_result, out)
""")

# ---- 3. the generated code gives sys~check to the same runtime entry -------------------------------------------------
edit(TOOL, """        return: 2
    count := c.lmx_graph_count(actuals)
    # A call chosen among declarations""", """        return: 2
    count := c.lmx_graph_count(actuals)
    if: c.lmx_graph_sys_member(g, head) = c.lmx_graph_intern("check", 5U)
        if: want_result != 0
            return: lm_graph_emit_evaluated(g, f, scope, application, temps, want_result, temp)
        c.fputs("        if: lmx_graph_eval_application_value(l2_g, lmx_call_code, ", f)
        status := lm_graph_emit_address(g, f, scope, application)
        c.fprintf(f, ", 0, 0) != 0~n            %s~n", leave_failure)
        return: status
    ---
    # A call chosen among declarations""")

patch = []
for name in (RUN, TOOL):
    target = HERE / "work" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text[name].encode("utf-8"))
    patch.extend(difflib.unified_diff(base[name].splitlines(True), text[name].splitlines(True), "a/" + name, "b/" + name))
    print(name, hashlib.sha256(base[name].encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text[name].encode("utf-8")).hexdigest()[:16])
(HERE / "sys.patch").write_bytes("".join(patch).encode("utf-8"))
