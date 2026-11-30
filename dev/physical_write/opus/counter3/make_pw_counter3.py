r"""opus, 2026-11-30: the third counter of the physical write, pwn03 (the second design,
dev/physical_write/opus/DESIGN-PHYSICAL-WRITE-2.md, section 4; accepted for the counter by Fable in 9.16). The same base as
pwn01 and pwn02: the published kernel (17ef30dab, run ea55840d, graph 54ffb461) and the published emitter (242bc66d).
One stderr line at every place the second design changes. Nothing else changes; the verdicts of the counter run are no
evidence, only the printed lines are used.

Lines (each "PW3-<tag>" on stderr; the run logs of the graph set and the self-tests keep it):
  kernel, lmx_graph_run.lm2:
    PW3-CONTRACT name|path   lmx_graph_eval_assignment reads the right side of `:=` into a place of kind 6 by contract 2
                             and the right side is a written group (lmx_graph_written_group)
    PW3-CONTRACT index       lmx_graph_eval_index_write reads a written group by contract 2 (information: no change)
    PW3-BARRIER scalar       lmx_graph_store_path_scalar: the barrier blocks the fresh cell (the store answers 4)
    PW3-IMMUTABLE r t d      a path write meets a place whose full type t is immutable; r 0: the interpreter's choice of
                             the branch (lmx_graph_eval_assignment), 1: the checked store (lmx_graph_replace_leaf),
                             2: the native L2 store (lmx_graph_leaf_store); d 0: the element itself (the record
                             lmx_graph_binding_leaf selects), d 1: only a leaf under a modifier record (Fable 9.17)
  kernel, lmx_graph.lm2:
    PW3-BARRIER slot path|index   the barrier of lmx_graph_write_slot blocks the element of a path write
                             (lmx_graph_replace_leaf) or of an index write (lmx_graph_index_write_parts)
  emitter, l2_graph_tool.lm2 (at translation):
    PW3-EMIT-CONTRACT name|path raw   lm_graph_emit_assignment_value reads a written group into a place of kind 6 by
                             contract 2; raw 1 for native L2
    PW3-EMIT-CONTRACT index  lm_graph_emit_assignment reads a written group of an index write by contract 2 (L3)

    python -I make_pw_counter3.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{lmx_graph_run,lmx_graph,l2_graph_tool,l2_graph_build}.lm2 and OUT_DIR/inputs.sha256 (the
published one, with the rows of the three changed modules); REPO is not changed.
"""
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
SRC = {
    "run": repo / "selfbuild/src/l2src/lmx_graph_run.lm2",
    "graph": repo / "selfbuild/src/l2src/lmx_graph.lm2",
    "tool": repo / "selfbuild/src/l2src/l2_graph_tool.lm2",
}
BASE = {"run": "ea55840d32444b52", "graph": "54ffb461", "tool": "242bc66d"}
text = {k: io.open(p, encoding="utf-8", newline="").read() for k, p in SRC.items()}
for k in text:
    h = hashlib.sha256(text[k].encode("utf-8")).hexdigest()
    if not h.startswith(BASE[k]):
        raise SystemExit("%s: base %s, expected %s" % (k, h[:16], BASE[k]))


def put(key, old, new):
    n = text[key].count(old)
    if n != 1:
        raise SystemExit("%s: not unique (%d): %r" % (key, n, old[:80]))
    text[key] = text[key].replace(old, new)


# --- lmx_graph.lm2: the slot barrier helper, before lmx_graph_write_slot ---
put("graph", r"""fn: lmx_graph_write_slot (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; @: value) int
""", r"""# ---- The counter pwn03 (dev/physical_write/opus/counter3/make_pw_counter3.py): not product code ----------------
# PW3-BARRIER slot: the element of holder at index is blocked by the barrier of lmx_graph_write_slot; route 1 a path
# write, 2 an index write. Each C call takes variables only.
fn: lmx_graph_pw3_slot (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; int: route) int
    c.LmxArena@: arena 0
    @: cell void 0
    int: blocked 0
    if: g = 0 || holder = 0
        return: 0
    arena := (cast: (c.LmxArena@) g\arena)
    if: c.lmx_graph_node_in(arena, (cast: (@) holder)) = 0
        return: 0
    cell := c.lmx_graph_cell_in(arena, holder, index)
    if: cell = 0
        return: 0
    blocked := c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U)
    if: blocked != 0 && route = 1
        c.fprintf(c.stderr, "PW3-BARRIER slot path\n")
    if: blocked != 0 && route = 2
        c.fprintf(c.stderr, "PW3-BARRIER slot index\n")
    return: 0
end: lmx_graph_pw3_slot

fn: lmx_graph_write_slot (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; @: value) int
""")
put("graph", r"""    if: lmx_graph_address_of(g, source, @ address) != 0
        return: 4
    if: lmx_graph_write_slot(g, inner, (cast: (size_t) magnitude), address) != 0""",
    r"""    if: lmx_graph_address_of(g, source, @ address) != 0
        return: 4
    lmx_graph_pw3_slot(g, inner, (cast: (size_t) magnitude), 2)
    if: lmx_graph_write_slot(g, inner, (cast: (size_t) magnitude), address) != 0""")

# --- lmx_graph_run.lm2: the helpers, before lmx_graph_replace_leaf ---
HELPERS = r"""# ---- The counter pwn03 (dev/physical_write/opus/counter3/make_pw_counter3.py): not product code ----------------
# PW3-CONTRACT name|path: the right side raw of `:=` into a place of kind 6, a written group read by contract 2.
fn: lmx_graph_pw3_contract (c.LmxGraph@: g; char@: name; @: raw) int
    if: lmx_graph_written_group(g, raw) = 0
        return: 0
    if: name != 0
        c.fprintf(c.stderr, "PW3-CONTRACT name\n")
    else:
        c.fprintf(c.stderr, "PW3-CONTRACT path\n")
    ---
    return: 0
end: lmx_graph_pw3_contract

# PW3-CONTRACT index: the right side of an index write, a written group read by contract 2.
fn: lmx_graph_pw3_index (c.LmxGraph@: g; @: raw) int
    if: lmx_graph_written_group(g, raw) != 0
        c.fprintf(c.stderr, "PW3-CONTRACT index\n")
    return: 0
end: lmx_graph_pw3_index

# PW3-BARRIER scalar: the fresh cell of a scalar path write is blocked by the barrier.
fn: lmx_graph_pw3_scalar (c.LmxGraph@: g; @: fresh) int
    int: blocked 0
    if: g = 0 || fresh = 0
        return: 0
    blocked := c.lmx_range_write_exact_blocked(g\arena, fresh, 0, 0, 0U)
    if: blocked != 0
        c.fprintf(c.stderr, "PW3-BARRIER scalar\n")
    return: 0
end: lmx_graph_pw3_scalar

# PW3-IMMUTABLE r t d: a path write meets a place of an immutable full type t; r names the route. d 0: the record
# today's reading of the place's kind selects (lmx_graph_binding_leaf, through private records only) is that place --
# the element itself, which the slice changes; d 1: only the leaf under a modifier record that the element write
# reaches (lmx_graph_receiving_place) is -- refused at the path step by the norm, not changed (Fable 9.17).
fn: lmx_graph_pw3_immutable (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: route) int
    c.Lmx@: inner 0
    size_t: at 0U
    @: leaf void 0
    int: type 0
    int: marked 0
    if: g = 0 || owner = 0
        return: 0
    leaf := c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, owner, slot))
    if: leaf != 0
        type := c.lmx_range_type_of(g\arena, leaf)
        marked := c.lmx_type_is_immutable(type)
        if: marked != 0
            c.fprintf(c.stderr, "PW3-IMMUTABLE %d %d 0\n", route, type)
            return: 0
        ---
    ---
    if: c.lmx_graph_receiving_place(g, owner, slot, @ inner, @ at) != 0
        return: 0
    leaf := c.lmx_graph_get_in(g, inner, at)
    if: leaf = 0
        return: 0
    type := c.lmx_range_type_of(g\arena, leaf)
    marked := c.lmx_type_is_immutable(type)
    if: marked != 0
        c.fprintf(c.stderr, "PW3-IMMUTABLE %d %d 1\n", route, type)
    return: 0
end: lmx_graph_pw3_immutable

"""
put("run", r"""fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    if: cell = 0 || lmx_graph_leaf_named(g, owner, slot, cell, @ inner, @ at) != 0
        return: 1
    return: c.lmx_graph_write_slot(g, inner, at, cell)""",
    HELPERS + r"""fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    lmx_graph_pw3_immutable(g, owner, slot, 1)
    if: cell = 0 || lmx_graph_leaf_named(g, owner, slot, cell, @ inner, @ at) != 0
        return: 1
    c.lmx_graph_pw3_slot(g, inner, at, 1)
    return: c.lmx_graph_write_slot(g, inner, at, cell)""")
put("run", r"""fn: lmx_graph_leaf_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    if: lmx_graph_leaf_named(g, owner, slot, cell, @ inner, @ at) != 0""",
    r"""fn: lmx_graph_leaf_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    lmx_graph_pw3_immutable(g, owner, slot, 2)
    if: lmx_graph_leaf_named(g, owner, slot, cell, @ inner, @ at) != 0""")
put("run", r"""    if: fresh = 0 || context = 0 || c.lmx_value_cell_context(g\arena, old) = 0
        return: 4
""", r"""    if: fresh = 0 || context = 0 || c.lmx_value_cell_context(g\arena, old) = 0
        return: 4
    lmx_graph_pw3_scalar(g, fresh)
""")
put("run", r"""    status := lmx_graph_read_received_value(g, code, operand, 2, @ value)""",
    r"""    lmx_graph_pw3_index(g, operand)
    status := lmx_graph_read_received_value(g, code, operand, 2, @ value)""")
put("run", r"""        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
        if: status != 0
            return: status
        cell := c.lmx_graph_place_cell(g, owner, slot)""",
    r"""        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
        if: status != 0
            return: status
        lmx_graph_pw3_immutable(g, owner, slot, 0)
        cell := c.lmx_graph_place_cell(g, owner, slot)""")
put("run", r"""    if: kind = 5 || kind = 6
        if: kind = 6
            contract := 2
        status := lmx_graph_read_received_value(g, code, c.lmx_graph_get_in(g, statement, 2U), contract, @ value)""",
    r"""    if: kind = 5 || kind = 6
        if: kind = 6
            contract := 2
            lmx_graph_pw3_contract(g, name, c.lmx_graph_get_in(g, statement, 2U))
        status := lmx_graph_read_received_value(g, code, c.lmx_graph_get_in(g, statement, 2U), contract, @ value)""")

# --- l2_graph_tool.lm2: PW3-EMIT-CONTRACT at translation ---
put("tool", r"""    if: kind != 1
        if: kind = 6
            contract := 2
        status := lm_graph_emit_received_operand(g, f, code, statement, 2U, contract, receiving_kind, temps, decl_names, decl_slots, decl_n, @ value)""",
    r"""    if: kind != 1
        if: kind = 6
            contract := 2
            @: pw3_raw void c.lmx_graph_get_in(g, statement, 2U)
            int: pw3_group (cast: (int) c.lmx_graph_written_group(g, pw3_raw))
            int: pw3_path (cast: (int) (name = 0))
            if: pw3_group != 0 && pw3_path != 0
                c.fprintf(c.stderr, "PW3-EMIT-CONTRACT path %d\n", raw)
            if: pw3_group != 0 && pw3_path = 0
                c.fprintf(c.stderr, "PW3-EMIT-CONTRACT name %d\n", raw)
            ---
        status := lm_graph_emit_received_operand(g, f, code, statement, 2U, contract, receiving_kind, temps, decl_names, decl_slots, decl_n, @ value)""")
put("tool", r"""        else:
            status := lm_graph_emit_received_operand(g, f, code, statement, 2U, 2, -1, temps, decl_names, decl_slots, decl_n, @ source)""",
    r"""        else:
            @: pw3_source void c.lmx_graph_get_in(g, statement, 2U)
            int: pw3_index_group (cast: (int) c.lmx_graph_written_group(g, pw3_source))
            if: pw3_index_group != 0
                c.fprintf(c.stderr, "PW3-EMIT-CONTRACT index\n")
            ---
            status := lm_graph_emit_received_operand(g, f, code, statement, 2U, 2, -1, temps, decl_names, decl_slots, decl_n, @ source)""")

dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
names = {"run": "lmx_graph_run.lm2", "graph": "lmx_graph.lm2", "tool": "l2_graph_tool.lm2"}
for key, name in names.items():
    io.open(dst / name, "w", encoding="utf-8", newline="").write(text[key])
# The builder of the published tree, as pwn02 and s2k04 had it over the S3 stage.
(dst / "l2_graph_build.lm2").write_bytes((repo / "selfbuild/src/l2src/l2_graph_build.lm2").read_bytes())
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = 0
for i, row in enumerate(lines):
    for name in names.values():
        rel = ("src/l2src/" + name).encode()
        if row.endswith(b"  " + rel):
            lines[i] = hashlib.sha256((dst / name).read_bytes()).hexdigest().encode() + b"  " + rel
            done += 1
if done != 3:
    raise SystemExit("inputs.sha256: %d rows" % done)
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for name in sorted(list(names.values()) + ["l2_graph_build.lm2"]):
    print(hashlib.sha256((dst / name).read_bytes()).hexdigest()[:16], name)
print(hashlib.sha256((out / "inputs.sha256").read_bytes()).hexdigest()[:16], "inputs.sha256")
