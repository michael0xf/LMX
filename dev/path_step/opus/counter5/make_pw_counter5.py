r"""opus, 2026-11-30: the counter pwn05 of the path-step design (dev/path_step/opus/DESIGN-PATH-STEP.md; Fable's review
dev/path_step/fable/REVIEW-DESIGN-PATH-STEP.md, sections 2 and 5). Over the published base (17ef30dab, run ea55840d).
Only stderr lines; nothing else changes; the verdicts of the counter run are no evidence.

Lines (route r: 1 read = lmx_graph_step, 2 write = lmx_graph_step_place, which the emitter also calls at translation,
3 construct = lmx_graph_construct_value -- Fable's review 8.1, the PS-CONSTRUCT line by its route number; PS-DECL takes
the mark ready when the found declaration is not deferred -- a ready value kept as a record, review 8.2):
    PS-THROUGH h k/n r [group]  the step's word found a field that holds a modifier record with the head h (family 3)
                                through the name of the declaration in it; k is the record's number among the owner's
                                fields with the head h, n their count; group: the record's one element is an unnamed group
    PS-DECL h r [exec]          the step's word found a kind-4 declaration (a computed declaration, head h: int, @, a C
                                type) through its place name; exec: the read executed it (lmx_graph_declared_value)
    PS-DECL5 h                  the read answered 5 for a kind-4 record with a place name (lmx_graph_step)
    PS-FN r                     the step's word found a record of the former fn or sub
    PS-SERVICE h r              the step's word found a builder service record with the head h ($...)
    PS-HEAD h r                 no field answered the step's word, and it equals the head of a kind-4 field of the owner
    PW-UNINIT k s               a path write whose selected element is a place without a value: k its kind (3, 8, 9);
                                s 0 the interpreter's choice of the branch, 1 the checked store, 2 the native L2 store

    python -I make_pw_counter5.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{lmx_graph_run,l2_graph_build,l2_graph_tool}.lm2 and OUT_DIR/inputs.sha256; REPO is not changed.
"""
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
SRC = {"run": repo / "selfbuild/src/l2src/lmx_graph_run.lm2"}
BASE = {"run": "ea55840d32444b52"}
text = {k: io.open(p, encoding="utf-8", newline="").read() for k, p in SRC.items()}
for k in text:
    h = hashlib.sha256(text[k].encode("utf-8")).hexdigest()
    if not h.startswith(BASE[k]):
        raise SystemExit("%s: base %s, expected %s" % (k, h[:16], BASE[k]))


def put(key, old, new):
    n = text[key].count(old)
    if n != 1:
        raise SystemExit("%s: not unique (%d): %r" % (key, n, old[:90]))
    text[key] = text[key].replace(old, new)


HELPERS = r"""# ---- The counter pwn05 (dev/path_step/opus/counter5/make_pw_counter5.py): not product code ---------------------
# The word of a step: its word, or the name of its occurrence form `[n]name`.
fn: lmx_graph_ps_word (c.LmxGraph@: g; @: step) char@
    char@: word c.lmx_graph_word_text(g, step)
    size_t: index 0U
    if: word != 0
        return: word
    if: c.lmx_graph_occurrence(g, step, @ index, @ word) = 0
        return: 0
    return: word
end: lmx_graph_ps_word

# The lines of the field at slot of owner that the step's word found; route 1 read, 2 write.
fn: lmx_graph_ps_found (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: step; int: route) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    @: raw void c.lmx_graph_get_in(g, owner, slot)
    @: other void 0
    @: first void 0
    char@: word lmx_graph_ps_word(g, step)
    char@: head 0
    size_t: total 0U
    size_t: order 0U
    size_t: i 0U
    int: grouped 0
    if: state = 0 || raw = 0 || c.lmx_graph_kind(g, raw) != 4
        return: 0
    head := c.lmx_graph_name_of(g, raw)
    if: head = 0 || head = word
        return: 0
    if: c.lmx_graph_declaration_receiver(head) = 3
        while: i < c.lmx_graph_count(owner)
            other := c.lmx_graph_get_in(g, owner, i)
            if: c.lmx_graph_kind(g, other) = 4 && c.lmx_graph_name_of(g, other) = head
                if: i = slot
                    order := total
                total := total + 1U
            ---
            i := i + 1U
        ---
        if: c.lmx_graph_count((cast: (c.Lmx@) raw)) = 1U
            first := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)
            if: c.lmx_graph_kind(g, first) = 4 && c.lmx_graph_name_of(g, first) = 0
                grouped := 1
            ---
        ---
        if: grouped != 0
            c.fprintf(c.stderr, "PS-THROUGH %s %d/%d %d group\n", head, (cast: (int) order), (cast: (int) total), route)
        else:
            c.fprintf(c.stderr, "PS-THROUGH %s %d/%d %d\n", head, (cast: (int) order), (cast: (int) total), route)
        ---
        return: 0
    if: head[0] = 36
        c.fprintf(c.stderr, "PS-SERVICE %s %d\n", head, route)
        return: 0
    if: head = state\w_fn || head = state\w_sub
        c.fprintf(c.stderr, "PS-FN %d\n", route)
        return: 0
    if: c.lmx_graph_declaration_place_name(g, raw) != 0
        if: lmx_graph_deferred_kind(g, raw) = 0
            c.fprintf(c.stderr, "PS-DECL %s %d ready\n", head, route)
            return: 0
        if: route = 1
            c.fprintf(c.stderr, "PS-DECL %s %d exec\n", head, route)
        else:
            c.fprintf(c.stderr, "PS-DECL %s %d\n", head, route)
        ---
    ---
    return: 0
end: lmx_graph_ps_found

# PS-HEAD: no field answered the step's word, and the word is the head of a kind-4 field of owner.
fn: lmx_graph_ps_head (c.LmxGraph@: g; c.Lmx@: owner; @: step; int: route) int
    @: other void 0
    char@: word lmx_graph_ps_word(g, step)
    size_t: i 0U
    if: word = 0 || owner = 0
        return: 0
    while: i < c.lmx_graph_count(owner)
        other := c.lmx_graph_get_in(g, owner, i)
        if: c.lmx_graph_kind(g, other) = 4 && c.lmx_graph_name_of(g, other) = word
            c.fprintf(c.stderr, "PS-HEAD %s %d\n", word, route)
            return: 0
        ---
        i := i + 1U
    ---
    return: 0
end: lmx_graph_ps_head

# PW-UNINIT: the element a path write selects (as the write finds it, under its modifier records) is a place without a
# value; s names the route.
fn: lmx_graph_ps_uninit (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: route) int
    c.Lmx@: inner 0
    size_t: at 0U
    @: leaf void 0
    int: kind 0
    if: g = 0 || owner = 0
        return: 0
    if: c.lmx_graph_receiving_place(g, owner, slot, @ inner, @ at) != 0
        return: 0
    leaf := c.lmx_graph_get_in(g, inner, at)
    kind := c.lmx_graph_kind(g, leaf)
    if: kind = 3 || kind = 8 || kind = 9
        c.fprintf(c.stderr, "PW-UNINIT %d %d\n", kind, route)
    return: 0
end: lmx_graph_ps_uninit

"""

# the helpers before lmx_graph_replace_leaf
put("run", "fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int\n",
    HELPERS + "fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int\n")
# PW-UNINIT on the checked store and the native L2 store
put("run", r"""fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    if: cell = 0""", r"""fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    lmx_graph_ps_uninit(g, owner, slot, 1)
    if: cell = 0""")
put("run", r"""fn: lmx_graph_leaf_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    if: lmx_graph_leaf_named""", r"""fn: lmx_graph_leaf_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    lmx_graph_ps_uninit(g, owner, slot, 2)
    if: lmx_graph_leaf_named""")
# PW-UNINIT at the interpreter's choice of the branch
put("run", r"""        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
        if: status != 0
            return: status
        cell := c.lmx_graph_place_cell(g, owner, slot)""", r"""        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
        if: status != 0
            return: status
        lmx_graph_ps_uninit(g, owner, slot, 0)
        cell := c.lmx_graph_place_cell(g, owner, slot)""")
# the construct route: lmx_graph_construct_value (Fable's review 8.1), route 3
put("run", r"""    if: op = state\w_deref
        slot := lmx_graph_step_index(g, (cast: (c.Lmx@) value), c.lmx_graph_get_in(g, path, 2U))
    else:""", r"""    if: op = state\w_deref
        slot := lmx_graph_step_index(g, (cast: (c.Lmx@) value), c.lmx_graph_get_in(g, path, 2U))
        if: slot >= c.lmx_graph_count((cast: (c.Lmx@) value))
            lmx_graph_ps_head(g, (cast: (c.Lmx@) value), c.lmx_graph_get_in(g, path, 2U), 3)
        else:
            lmx_graph_ps_found(g, (cast: (c.Lmx@) value), slot, c.lmx_graph_get_in(g, path, 2U), 3)
        ---
    else:""")
# the read route: lmx_graph_step
put("run", r"""    owner := (cast: (c.Lmx@) base)
    slot := lmx_graph_step_index(g, owner, step)
    if: slot >= c.lmx_graph_count(owner)
        return: 3
    status := lmx_graph_binding_read(g, owner, slot, 1, @ field)""", r"""    owner := (cast: (c.Lmx@) base)
    slot := lmx_graph_step_index(g, owner, step)
    if: slot >= c.lmx_graph_count(owner)
        lmx_graph_ps_head(g, owner, step, 1)
        return: 3
    lmx_graph_ps_found(g, owner, slot, step, 1)
    status := lmx_graph_binding_read(g, owner, slot, 1, @ field)""")
put("run", r"""    if: lmx_graph_deferred_kind(g, field) = 0 && c.lmx_graph_kind(g, field) = 4 && c.lmx_graph_declaration_place_name(g, field) != 0
        return: 5""", r"""    if: lmx_graph_deferred_kind(g, field) = 0 && c.lmx_graph_kind(g, field) = 4 && c.lmx_graph_declaration_place_name(g, field) != 0
        c.fprintf(c.stderr, "PS-DECL5 %s\n", c.lmx_graph_name_of(g, field))
        return: 5""")
# the write route: lmx_graph_step_place
put("run", r"""    owner := (cast: (c.Lmx@) base)
    slot := lmx_graph_step_index(g, owner, step)
    if: slot >= c.lmx_graph_count(owner)
        return: 3
    field := c.lmx_graph_get_in(g, owner, slot)""", r"""    owner := (cast: (c.Lmx@) base)
    slot := lmx_graph_step_index(g, owner, step)
    if: slot >= c.lmx_graph_count(owner)
        lmx_graph_ps_head(g, owner, step, 2)
        return: 3
    lmx_graph_ps_found(g, owner, slot, step, 2)
    field := c.lmx_graph_get_in(g, owner, slot)""")

dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
io.open(dst / "lmx_graph_run.lm2", "w", encoding="utf-8", newline="").write(text["run"])
(dst / "l2_graph_build.lm2").write_bytes((repo / "selfbuild/src/l2src/l2_graph_build.lm2").read_bytes())
# The published emitter (242bc66d): the S3 stage holds an older one, and the published inputs.sha256 names this one
# (pwn05 stopped at the stage verification without it).
(dst / "l2_graph_tool.lm2").write_bytes((repo / "selfbuild/src/l2src/l2_graph_tool.lm2").read_bytes())
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = 0
for i, row in enumerate(lines):
    rel = b"src/l2src/lmx_graph_run.lm2"
    if row.endswith(b"  " + rel):
        lines[i] = hashlib.sha256((dst / "lmx_graph_run.lm2").read_bytes()).hexdigest().encode() + b"  " + rel
        done += 1
if done != 1:
    raise SystemExit("inputs.sha256: %d rows" % done)
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for name in ("lmx_graph_run.lm2", "l2_graph_build.lm2", "l2_graph_tool.lm2"):
    print(hashlib.sha256((dst / name).read_bytes()).hexdigest()[:16], name)
print(hashlib.sha256((out / "inputs.sha256").read_bytes()).hexdigest()[:16], "inputs.sha256")
