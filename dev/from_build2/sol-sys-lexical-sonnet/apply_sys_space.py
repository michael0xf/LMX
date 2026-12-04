"""SOL-SONNET-SYS-LEXICAL-NAMESPACE-20261204-12: `sys` as a Structure of the traversal's namespace.

Copies lmx_graph_run.lm2 of the checkout into work/ (beside this script), edits the copy and writes sys-space.patch with
paths relative to the repository root. The checkout is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_sys_space.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-sys-lexical-sonnet"
NAME = "dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2"
base = (ROOT / NAME).read_bytes().decode("utf-8")
text = base
eol = "\r\n" if "\r\n" in text else "\n"


def real(s):
    return s.replace("~", chr(92)).replace("\n", eol)


def edit(old, new):
    global text
    found = text.count(real(old))
    if found != 1:
        raise SystemExit("expected one %r, found %d" % (old[:90], found))
    text = text.replace(real(old), real(new))


SYSTEM = """# ---- The system level of a traversal's namespace ------------------------------------------------------------------------
# `sys` is an ordinary Structure of the namespace, kept in a level of its own beyond the root: the ordinary search reads
# it only after every written declaration, of a caller or of a lexical level, has answered nothing, so a written `sys`
# has the ordinary priority. Its members are ordinary methods whose entry the kernel installs. The level and what it
# holds are values of namespace rows, which the collector marks (lmx_gc_graph); each traversal makes its own.

# What the system level of the live traversal answers to name, or 0.
fn: lmx_graph_system_binding (c.LmxGraph@: g; char@: name; @@: declared) @
    c.LmxGraphSpace@: space c.lmx_graph_space(g)
    c.Lmx@: level 0
    @: value void 0
    if: space = 0 || name = 0
        return: 0
    level := (cast: (c.Lmx@) c.lmx_graph_space_find(g, (cast: (c.Lmx@) space~root), c.lmx_graph_intern("()system", 8U)))
    if: level = 0
        return: 0
    value := c.lmx_graph_space_find(g, level, name)
    if: value != 0
        declared[0] := lmx_graph_binding_declared(g, level, value)
    return: value
end: lmx_graph_system_binding

# The one reception of a graph address by a system operation: the operand read as a call head or a pointer formal reads
# an address (lmx_graph_read_received_value, contract 2) and followed to its target (lmx_graph_target). Nothing of the
# target runs. 0 and the Structure in out; 3 no address; 8 an address that is not a Structure.
fn: lmx_graph_system_address (c.LmxGraph@: g; c.Lmx@: scope; @: operand; c.Lmx@@: out) int
    @: raw void 0
    @: target void 0
    int: status 0
    out[0] := 0
    status := lmx_graph_read_received_value(g, scope, operand, 2, @ raw)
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
end: lmx_graph_system_address

# The static check of calls the explicit preflight does, started at target (a Structure, or a method with its own data and
# code). Nothing of target runs. found takes the check's answer (0, no refusal). 0, or 1/4/5 when it cannot be made.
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

# The native entry of `sys~check`, by the one convention of an installed entry (as a generated method's): the frame of the
# call is opened as for any method, the formal `target` is read by its name, and the check's answer is the result.
fn: lmx_graph_system_check_entry (@: owner; @@: refs; size_t: nargs; @: dest; @@: out; c.LmxArena@: arena; c.Lmx@: code; c.LmxWalkValue@: input; c.LmxWalkValue@: result) int
    c.LmxGraph@: g 0
    c.LmxGraphFrame: frame
    c.Lmx@: target 0
    int: found 0
    int: status 0
    if: arena = 0 || result = 0
        return: 1
    g := (cast: (c.LmxGraph@) arena~graph_metadata)
    if: g = 0
        return: 1
    status := lmx_graph_work_open_data(g, code, (cast: (c.Lmx@) owner), @ frame)
    if: status != 0
        return: status
    status := lmx_graph_system_address(g, code, c.lmx_graph_word_of(g, c.lmx_graph_intern("target", 6U)), @ target)
    if: status = 0
        status := lmx_graph_system_check(g, target, @ found)
    if: status = 0
        status := c.lmx_expr_make_int(found, result)
    status := lmx_graph_work_finish(g, @ frame, status)
    if: status != 0
        return: status
    return: c.lmx_call_result_value(arena, code, result, dest, out, result)
end: lmx_graph_system_check_entry

# Make the system level of the traversal of root: `sys` holding the declaration `fn: check (@: target) int` with an empty
# code, the kernel's entry installed on the declaration (lmx_graph_fn_make gives it to the method it creates). With no
# entry the empty code returns nothing, so the call fails rather than answering success. 0, or 1.
fn: lmx_graph_system_open (c.LmxGraph@: g; c.Lmx@: root) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@: w_sys c.lmx_graph_intern("sys", 3U)
    char@: w_check c.lmx_graph_intern("check", 5U)
    char@: w_target c.lmx_graph_intern("target", 6U)
    char@: w_level c.lmx_graph_intern("()system", 8U)
    c.Lmx@: level 0
    c.Lmx@: system 0
    c.Lmx@: decl 0
    c.Lmx@: args 0
    c.Lmx@: code 0
    c.Lmx@: pointer 0
    @: formal void 0
    if: state = 0 || w_sys = 0 || w_check = 0 || w_target = 0 || w_level = 0
        return: 1
    level := c.lmx_graph_lmx(g, 0, 1U)
    if: level = 0
        return: 1
    system := c.lmx_graph_lmx(g, level, 1U)
    if: system = 0 || c.lmx_graph_name_address(g, (cast: (@) system), w_sys) != 0
        return: 1
    decl := c.lmx_graph_lmx(g, system, 4U)
    if: decl = 0 || c.lmx_graph_name_address(g, (cast: (@) decl), state~w_fn) != 0
        return: 1
    args := c.lmx_graph_lmx(g, decl, 1U)
    code := c.lmx_graph_lmx(g, decl, 0U)
    pointer := c.lmx_types_pointer_of((cast: (c.LmxArena@) g~arena), 0, 1U)
    if: args = 0 || code = 0 || pointer = 0
        return: 1
    if: c.lmx_graph_leaf_write(g, pointer, 0, @ formal) != 0 || c.lmx_graph_name_address(g, formal, w_target) != 0
        return: 1
    if: c.lmx_graph_put_in(g, args, 0U, formal) != 0 || c.lmx_graph_put_in(g, decl, 0U, c.lmx_graph_word(g, "check", 5U)) != 0
        return: 1
    if: c.lmx_graph_put_in(g, decl, 1U, (cast: (@) args)) != 0 || c.lmx_graph_put_in(g, decl, 2U, c.lmx_graph_word(g, "int", 3U)) != 0
        return: 1
    if: c.lmx_graph_put_in(g, decl, 3U, (cast: (@) code)) != 0 || c.lmx_graph_put_in(g, system, 0U, (cast: (@) decl)) != 0
        return: 1
    if: c.lmx_graph_put_in(g, level, 0U, (cast: (@) system)) != 0
        return: 1
    if: c.lmx_native_install((cast: (c.LmxArena@) g~arena), decl, (cast: (c.LmxPrimitiveEntry) c.lmx_graph_system_check_entry), 0, 0, "lmx_graph_system_check_entry", 0, 0) != 0
        return: 1
    # The rows come first: from here the level and everything under it are held.
    if: c.lmx_graph_space_put(g, root, w_level, (cast: (@) level)) != 0 || c.lmx_graph_space_put(g, level, w_sys, (cast: (@) system)) != 0
        return: 1
    return: (cast: (int) (lmx_graph_space_declare(g, system, decl) != 0))
end: lmx_graph_system_open

"""

# ---- 1. the system level and its first member ------------------------------------------------------------------------
marker = real("# The contracts of the receivers fn and sub (Codex 0605/0615")
at = text.index(marker)
text = text[:at] + real(SYSTEM) + text[at:]

edit("""        status := 1
    return: status
end: lmx_graph_receivers_open
""", """        status := 1
    if: status = 0
        status := lmx_graph_system_open(g, root)
    return: status
end: lmx_graph_receivers_open
""")

# ---- 2. the ordinary search ends at the system level -----------------------------------------------------------------
edit("""        below := current
        current := (cast: (c.Lmx@) current~parent)
    ---
    return: 0

# The receiver's side of private""", """        below := current
        current := (cast: (c.Lmx@) current~parent)
    ---
    return: lmx_graph_system_binding(g, name, declared)

# The receiver's side of private""")

# ---- 3. the call-level walk takes its entry callee apart, and offers no method that already has an entry for emission -
edit("""fn: lmx_graph_compile_levels (c.LmxGraph@: g; c.Lmx@: data; c.Lmx@: body; c.Lmx@@@: methods; size_t@: method_count) int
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
edit("""        if: methods != 0 && c.lmx_graph_method(g, callee) != 0
            status := c.lmx_graph_scan_add(methods, method_count, @ method_capacity, callee)
""", """        # A method with an installed entry (a system member) is no written body to emit.
        if: methods != 0 && c.lmx_graph_method(g, callee) != 0 && c.lmx_native_entry((cast: (c.LmxArena@) g~arena), callee) = 0
            status := c.lmx_graph_scan_add(methods, method_count, @ method_capacity, callee)
""")
edit("""    c.free((cast: (@) calls))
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
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "sys-space.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
