r"""opus, 2026-11-30: the counter of the physical write (dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md, draft 4,
section 4; Fable, sections 6-8 of his review): the S2 kernel with the fix (dev/structural_call/opus/s2-fix/tree, kernel
ea55840d) and the published emitter, with one stderr line at every branch the design removes or changes. Nothing else
changes; the verdicts of the counter run are no evidence, only the printed lines are used.

Lines (each "PW-<tag>" on stderr; the run logs of the graph set and the self-tests keep it):
  kernel, lmx_graph_run.lm2:
    PW-R8            lmx_graph_store_path_int refuses a field that declares no int
    PW-R11           lmx_graph_store_path_reference refuses a field of no reference kind or an inadmissible target
    PW-R13 / PW-R16  lmx_graph_store_path_scalar: no scalar pool / no fresh cell or context
    PW-KIND          lmx_graph_eval_assignment refuses a path field of no int, reference or scalar kind (answer 4)
    PW-CONTRACT2     the right side of a path write, a written group, is read by contract 2 (field kind 6)
    PW-INT-EVAL n    the int branch of a path write: lmx_graph_eval_number answers n (not 0)
    PW-REF-NUMBER checked|native  a path write of a number into a field of kind 5 or 6
    PW-CONVERT       lmx_graph_store_path_scalar converts a value of another pool to the field's type
    PW-R41           lmx_graph_receiving_place refuses a modifier record without one operand
    PW-DESCENT       the path write descends under at least one modifier record
    PW-ROUTE path    a path write reaches lmx_graph_write_slot
  kernel, lmx_graph.lm2:
    PW-ROUTE index   an index write reaches lmx_graph_write_slot
    PW-INDEX-NUMBER  the checked index write refuses a source that is no address (a number)
    PW-NATIVE-INDEX-NUMBER  the native L2 index store takes a number as an address
    PW-NATIVE-INDEX-NONADDRESS  the native L2 index store takes a source that is no int and no address (null)
    PW-SLOT node|cell|access|barrier  lmx_graph_write_slot refuses, by the check that refuses (after a PW-ROUTE line
                     the refusal belongs to that route; without one, to publication or a self-test)
  emitter, l2_graph_tool.lm2 (at translation):
    PW-EMIT-2        the native L2 path write is not emitted (field context not 1, 5, 6)
    PW-CTX-OWNKIND   lm_graph_path_context answers 0 by the field's own kind
    PW-EMIT-METHOD-0 lm_graph_native_methods refuses (2) on a context answer 0
    PW-EMIT-ROOT-0   the root is refused (2) on a context answer 0
  emitted code (at run time, native L3):
    PW-L3-KIND       the emitted kind check of a path write refuses

    python -I make_pw_counter.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{lmx_graph_run,lmx_graph,l2_graph_tool,l2_graph_build}.lm2 and OUT_DIR/inputs.sha256 (the
S2-fix tree's, with the rows of the three changed modules); REPO is not changed.
"""
import hashlib
import io
import shutil
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
FIX = repo / "dev/structural_call/opus/s2-fix/tree"
SRC = {
    "run": FIX / "src/l2src/lmx_graph_run.lm2",
    "graph": repo / "selfbuild/src/l2src/lmx_graph.lm2",
    "tool": repo / "selfbuild/src/l2src/l2_graph_tool.lm2",
}
text = {k: io.open(p, encoding="utf-8", newline="").read() for k, p in SRC.items()}


def put(key, old, new):
    n = text[key].count(old)
    if n != 1:
        raise SystemExit("%s: not unique (%d): %r" % (key, n, old[:80]))
    text[key] = text[key].replace(old, new)


def line(tag, indent):
    return indent + 'c.fputs("' + tag + r'\n", c.stderr)' + "\n"


# --- lmx_graph_run.lm2 ---
put("run", r"""    if: lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot)) != 1
        return: 1
    return: lmx_graph_replace_leaf(g, owner, slot, c.lmx_graph_int(g, number))""",
    r"""    if: lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot)) != 1
""" + line("PW-R8", "        ") + r"""        return: 1
    return: lmx_graph_replace_leaf(g, owner, slot, c.lmx_graph_int(g, number))""")
put("run", r"""    if: (kind != 5 && kind != 6) || c.lmx_graph_reference_payload(g, kind, value, @ target) != 0
        return: 4""",
    r"""    if: (kind != 5 && kind != 6) || c.lmx_graph_reference_payload(g, kind, value, @ target) != 0
""" + line("PW-R11", "        ") + "        return: 4")
put("run", r"""    if: pool = 0
        return: 4
    fresh := c.lmx_arena_scalar_cells_profiled(""",
    r"""    if: pool = 0
""" + line("PW-R13", "        ") + r"""        return: 4
    fresh := c.lmx_arena_scalar_cells_profiled(""")
put("run", r"""    if: fresh = 0 || context = 0 || c.lmx_value_cell_context(g\arena, old) = 0
        return: 4""",
    r"""    if: fresh = 0 || context = 0 || c.lmx_value_cell_context(g\arena, old) = 0
""" + line("PW-R16", "        ") + "        return: 4")
put("run", r"""        if: kind != 1 && kind != 5 && kind != 6 && lmx_graph_scalar_pool(g, cell) = 0
            return: 4""",
    r"""        if: kind != 1 && kind != 5 && kind != 6 && lmx_graph_scalar_pool(g, cell) = 0
""" + line("PW-KIND", "            ") + "            return: 4")
put("run", r"""    if: kind = 5 || kind = 6
        if: kind = 6
            contract := 2
""",
    r"""    if: kind = 5 || kind = 6
        if: kind = 6
            contract := 2
            if: name = 0 && lmx_graph_written_group(g, c.lmx_graph_get_in(g, statement, 2U)) != 0
""" + line("PW-CONTRACT2", "                ") + "            ---\n")
# Fable, LMX-OPUS-PW-COUNTER-BASE-20261130-01: the writes that succeed today and change by the rule.
put("run", r"""    status := lmx_graph_eval_number(g, code, c.lmx_graph_get_in(g, statement, 2U), @ number)
    if: status != 0
        return: status
    if: name != 0 && mode = 0
        return: lmx_graph_place_store_int(g, code, token, number)""",
    r"""    status := lmx_graph_eval_number(g, code, c.lmx_graph_get_in(g, statement, 2U), @ number)
    if: status != 0 && name = 0
        c.fprintf(c.stderr, "PW-INT-EVAL %d\n", status)
    ---
    if: status != 0
        return: status
    if: name != 0 && mode = 0
        return: lmx_graph_place_store_int(g, code, token, number)""")
put("run", r"""    if: c.lmx_graph_kind(g, (cast: (@) owner)) != 4
        return: 4
    kind := lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot))""",
    r"""    if: c.lmx_graph_kind(g, (cast: (@) owner)) != 4
        return: 4
    if: c.lmx_graph_kind(g, value) = 1
""" + line("PW-REF-NUMBER checked", "        ") + r"""    kind := lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot))""")
put("run", r"""fn: lmx_graph_path_reference_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: kind; @: value) int
    @: cell void c.lmx_graph_reference_holding(g, kind, c.lmx_graph_reference_target(g, value))
""",
    r"""fn: lmx_graph_path_reference_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: kind; @: value) int
    @: cell void c.lmx_graph_reference_holding(g, kind, c.lmx_graph_reference_target(g, value))
    if: c.lmx_graph_kind(g, value) = 1
""" + line("PW-REF-NUMBER native", "        ") + "    ---\n")
put("run", r"""    if: pool = 0
""" + line("PW-R13", "        ") + r"""        return: 4
""",
    r"""    if: pool = 0
""" + line("PW-R13", "        ") + r"""        return: 4
    if: lmx_graph_scalar_pool(g, value) != pool
""" + line("PW-CONVERT", "        ") + "    ---\n")
put("run", r"""    if: c.lmx_graph_receiving_place(g, owner, slot, inner, at) != 0
        return: 1
""",
    r"""    if: c.lmx_graph_receiving_place(g, owner, slot, inner, at) != 0
""" + line("PW-R41", "        ") + r"""        return: 1
    if: inner[0] != owner
""" + line("PW-DESCENT", "        ") + "    ---\n")
put("run", r"""    return: c.lmx_graph_write_slot(g, inner, at, cell)
end: lmx_graph_replace_leaf""",
    line("PW-ROUTE path", "    ") + r"""    return: c.lmx_graph_write_slot(g, inner, at, cell)
end: lmx_graph_replace_leaf""")

# --- lmx_graph.lm2 ---
put("graph", r"""    if: lmx_graph_address_of(g, source, @ address) != 0
        return: 4
    if: lmx_graph_write_slot(g, inner, (cast: (size_t) magnitude), address) != 0""",
    r"""    if: lmx_graph_address_of(g, source, @ address) != 0
""" + line("PW-INDEX-NUMBER", "        ") + r"""        return: 4
""" + line("PW-ROUTE index", "    ") + r"""    if: lmx_graph_write_slot(g, inner, (cast: (size_t) magnitude), address) != 0""")
put("graph", r"""fn: lmx_graph_reference_index_store (c.LmxGraph@: g; c.Lmx@: holder; ullong: magnitude; int: negative; @: source) int
    return: lmx_graph_element_store((cast: (c.LmxArena@) g\arena), lmx_graph_reference_element(holder, magnitude, negative), lmx_graph_reference_target(g, source))""",
    r"""fn: lmx_graph_reference_index_store (c.LmxGraph@: g; c.Lmx@: holder; ullong: magnitude; int: negative; @: source) int
    @: probe void 0
    int: numeric 0
    if: lmx_graph_kind(g, source) = 1
        numeric := 1
    if: (lmx_graph_kind(g, source) = 8 || lmx_graph_kind(g, source) = 9) && lmx_graph_kind(g, lmx_graph_reference_cell(g, source)) = 1
        numeric := 1
    if: numeric != 0
""" + line("PW-NATIVE-INDEX-NUMBER", "        ") + r"""    if: numeric = 0 && lmx_graph_address_of(g, source, @ probe) != 0
""" + line("PW-NATIVE-INDEX-NONADDRESS", "        ") + r"""    return: lmx_graph_element_store((cast: (c.LmxArena@) g\arena), lmx_graph_reference_element(holder, magnitude, negative), lmx_graph_reference_target(g, source))""")
put("graph", r"""    if: c.lmx_graph_node_in(arena, (cast: (@) holder)) = 0
        return: 1
    cell := c.lmx_graph_cell_in(arena, holder, index)
    if: cell = 0 || c.lmx_value_cell_access(arena, cell, @ read, @ write) != 0 || write = 0 || c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U) != 0
        return: 1""",
    r"""    if: c.lmx_graph_node_in(arena, (cast: (@) holder)) = 0
""" + line("PW-SLOT node", "        ") + r"""        return: 1
    cell := c.lmx_graph_cell_in(arena, holder, index)
    if: cell = 0
""" + line("PW-SLOT cell", "        ") + r"""    else:
        if: c.lmx_value_cell_access(arena, cell, @ read, @ write) != 0 || write = 0
""" + line("PW-SLOT access", "            ") + r"""        else:
            if: c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U) != 0
""" + line("PW-SLOT barrier", "                ") + r"""            ---
        ---
    ---
    if: cell = 0 || c.lmx_value_cell_access(arena, cell, @ read, @ write) != 0 || write = 0 || c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U) != 0
        return: 1""")

# --- l2_graph_tool.lm2 ---
put("tool", r"""            if: fixed_kind != 1 && fixed_kind != 5 && fixed_kind != 6
                return: 2""",
    r"""            if: fixed_kind != 1 && fixed_kind != 5 && fixed_kind != 6
""" + line("PW-EMIT-2", "                ") + "                return: 2")
put("tool", r"""    if: kind = 1 || kind = 5 || kind = 6
        return: kind
    return: 0
end: lm_graph_path_context""",
    r"""    if: kind = 1 || kind = 5 || kind = 6
        return: kind
""" + line("PW-CTX-OWNKIND", "    ") + r"""    return: 0
end: lm_graph_path_context""")
put("tool", r"""        answer := lm_graph_context_walk(g, methods[i], (cast: (@) lm_graph_context_body(g, methods[i])))
        if: answer = 0
            return: 2""",
    r"""        answer := lm_graph_context_walk(g, methods[i], (cast: (@) lm_graph_context_body(g, methods[i])))
        if: answer = 0
""" + line("PW-EMIT-METHOD-0", "            ") + "            return: 2")
put("tool", r"""            if: root_context = 0
                r := 2""",
    r"""            if: root_context = 0
""" + line("PW-EMIT-ROOT-0", "                ") + "                r := 2")
put("tool", r"""        c.fprintf(f, "        if: l2_k%d != 1 && l2_k%d != 5 && l2_k%d != 6\n            %s\n", place_kind, place_kind, place_kind, leave_failure)""",
    r"""        c.fprintf(f, "        if: l2_k%d != 1 && l2_k%d != 5 && l2_k%d != 6\n            c.fputs(\"PW-L3-KIND\\n\", c.stderr)\n            %s\n", place_kind, place_kind, place_kind, leave_failure)""")

dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
names = {"run": "lmx_graph_run.lm2", "graph": "lmx_graph.lm2", "tool": "l2_graph_tool.lm2"}
for key, name in names.items():
    io.open(dst / name, "w", encoding="utf-8", newline="").write(text[key])
shutil.copyfile(repo / "selfbuild/src/l2src/l2_graph_build.lm2", dst / "l2_graph_build.lm2")
# The dry self-test of Sonnet (Fable, 9.5 and his check of the controls): two bound assertions in
# graph_fn_data_typed.lm2, run in the counter window, where they must pass on the base.
TEST = "tests/dyn/graph_fn_data_typed.lm2"
(out / "tests/dyn").mkdir(parents=True, exist_ok=True)
shutil.copyfile(repo / "dev/physical_write/sonnet/selftest-dry/graph_fn_data_typed.lm2", out / TEST)
lines = (FIX / "inputs.sha256").read_bytes().split(b"\n")
done = 0
for i, row in enumerate(lines):
    for rel_s, path in [("src/l2src/" + n, dst / n) for n in names.values()] + [(TEST, out / TEST)]:
        rel = rel_s.encode()
        if row.endswith(b"  " + rel):
            lines[i] = hashlib.sha256(path.read_bytes()).hexdigest().encode() + b"  " + rel
            done += 1
if done != 4:
    raise SystemExit("inputs.sha256: %d rows" % done)
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for name in sorted(names.values()) + ["l2_graph_build.lm2"]:
    print(hashlib.sha256((dst / name).read_bytes()).hexdigest()[:16], name)
