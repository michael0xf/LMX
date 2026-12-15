r"""opus, 2026-11-30: the second counter of the physical write, pwn02 (Fable, OPUS-FABLE-PW-COUNTER-LISTS-20261130-02,
"decisions", point 4; his review 9.7). The same base as pwn01: the S2 kernel with the fix (published 17ef30dab, kernel
ea55840d) and the published emitter. One stderr line at every branch the pwn01 lines did not see. Nothing else changes;
the verdicts of the counter run are no evidence, only the printed lines are used. pwn01's own lines are not in this tree.

Lines (each "PW-<tag>" on stderr; the run logs of the graph set and the self-tests keep it). <act> is the activation
of the arena when the line is printed (the extractor matches it with the write's marker):
  kernel, lmx_graph_run.lm2:
    PW-REF-KIND f v      a reference path write (checked or native L2) into a field of kind f, of a value to which
                         rules d and e give the kind v (1 for a number, 0 for no address), v != f
    PW-REF-PLACE k       the same writes, of a value of kind 3, 8 or 9 (rule a answers 4)
    PW-GROUP k           the right side of a path write is a written group (lmx_graph_written_group) and the field's
                         kind k is not 6 (k 0: a scalar field)
    PW-INT-BEGIN <act> <form>   the int branch of a path write starts reading its right side; form: 1 an int literal, 2 a
                         name, 3 a call, 4 a path or an index, 5 another expression (a one-field group counts as its field)
    PW-INT-END <act> <status>   the same read has answered status
    PW-INT-VIA-NAMED k <act>    lmx_graph_named_int read an int from a value of kind k (not 1, not 3)
    PW-INT-VIA-PATH k <act>     a path or index read in lmx_graph_eval_number gave a value of kind k (not 1) and its int
    PW-INT-VIA-FOREIGN <act>    lmx_graph_result_int read an int from a FOREIGN result
    PW-INT-RESULT n <act>       lmx_graph_result_int refuses with n (4 or 5)
  emitter, l2_graph_tool.lm2 (at translation):
    PW-EMIT-INT k named count raw   an int path write is emitted; k, named and count describe its right side (kind,
                         a head word, the number of fields), raw is 1 for native L2

    python -I make_pw_counter2.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{lmx_graph_run,l2_graph_tool,l2_graph_build}.lm2 and OUT_DIR/inputs.sha256 (the published one, with the rows
of the two changed modules); REPO is not changed.
"""
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
SRC = {
    "run": repo / "selfbuild/src/l2src/lmx_graph_run.lm2",
    "tool": repo / "selfbuild/src/l2src/l2_graph_tool.lm2",
}
BASE = {"run": "ea55840d32444b52", "tool": "242bc66d"}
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


# --- lmx_graph_run.lm2: the helpers of the counter, before lmx_graph_replace_leaf ---
HELPERS = r"""# ---- The counter pwn02 (dev/physical_write/opus/counter2/make_pw_counter2.py): not product code ----------------
# The activation of the arena, the key the extractor matches the lines of one write with.
fn: lmx_graph_pw_act (c.LmxGraph@: g) @
    if: g = 0 || g\arena = 0
        return: (cast: (@) 0)
    return: (cast: (@) g\arena\activation)
end: lmx_graph_pw_act

# The form of the right side of a path write: 1 an int literal, 2 a name, 3 a call, 4 a path or an index, 5 another
# expression; a one-field group counts as its field.
fn: lmx_graph_pw_form (c.LmxGraph@: g; @: raw) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    @: inner void raw
    char@: word 0
    while: c.lmx_graph_kind(g, inner) = 4 && c.lmx_graph_name_of(g, inner) = 0 && c.lmx_graph_count((cast: (c.Lmx@) inner)) = 1U
        inner := c.lmx_graph_get_in(g, (cast: (c.Lmx@) inner), 0U)
    ---
    if: c.lmx_graph_kind(g, inner) = 1
        return: 1
    if: c.lmx_graph_kind(g, inner) = 2
        return: 2
    if: c.lmx_graph_kind(g, inner) != 4
        return: 0
    if: c.lmx_graph_name_of(g, inner) != 0 || c.lmx_graph_application_parts(g, inner, 0, 0, 0) != 0
        return: 3
    if: state != 0 && c.lmx_graph_count((cast: (c.Lmx@) inner)) = 3U
        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) inner), 1U))
        if: word = state\w_deref || word = state\w_index
            return: 4
        ---
    ---
    return: 5
end: lmx_graph_pw_form

# The lines of one int read: each C call takes variables only (a C call takes no two call results as actuals).
fn: lmx_graph_pw_begin (c.LmxGraph@: g; @: raw) int
    @: act void lmx_graph_pw_act(g)
    int: form lmx_graph_pw_form(g, raw)
    c.fprintf(c.stderr, "PW-INT-BEGIN %p %d\n", act, form)
    return: 0
end: lmx_graph_pw_begin

fn: lmx_graph_pw_end (c.LmxGraph@: g; int: status) int
    @: act void lmx_graph_pw_act(g)
    c.fprintf(c.stderr, "PW-INT-END %p %d\n", act, status)
    return: 0
end: lmx_graph_pw_end

# tag 1: PW-INT-VIA-NAMED, 2: PW-INT-VIA-PATH; with the kind of value.
fn: lmx_graph_pw_via (c.LmxGraph@: g; int: tag; @: value) int
    @: act void lmx_graph_pw_act(g)
    int: kind (cast: (int) c.lmx_graph_kind(g, value))
    if: tag = 1
        c.fprintf(c.stderr, "PW-INT-VIA-NAMED %d %p\n", kind, act)
    else:
        c.fprintf(c.stderr, "PW-INT-VIA-PATH %d %p\n", kind, act)
    ---
    return: 0
end: lmx_graph_pw_via

# n 4 or 5: PW-INT-RESULT n; n 0: PW-INT-VIA-FOREIGN.
fn: lmx_graph_pw_result (c.LmxGraph@: g; int: n) int
    @: act void lmx_graph_pw_act(g)
    if: n = 0
        c.fprintf(c.stderr, "PW-INT-VIA-FOREIGN %p\n", act)
    else:
        c.fprintf(c.stderr, "PW-INT-RESULT %d %p\n", n, act)
    ---
    return: 0
end: lmx_graph_pw_result

# The kind rules d and e give value in a named reference write, against the field's kind: a line when they differ.
fn: lmx_graph_pw_ref_line (c.LmxGraph@: g; int: field; @: value) int
    @: address void 0
    int: kind (cast: (int) c.lmx_graph_kind(g, value))
    int: rule 0
    if: kind = 3 || kind = 8 || kind = 9
        c.fprintf(c.stderr, "PW-REF-PLACE %d\n", kind)
        return: 0
    if: kind = 5 || kind = 6
        rule := kind
    else:
        if: kind = 1
            rule := 1
        else:
            if: c.lmx_graph_address_of(g, value, @ address) = 0
                rule := 6
                if: c.lmx_graph_kind(g, address) = 1
                    rule := 5
                ---
            ---
        ---
    ---
    if: rule != field
        c.fprintf(c.stderr, "PW-REF-KIND %d %d\n", field, rule)
    ---
    return: 0
end: lmx_graph_pw_ref_line

"""
put("run", "# A path write replaces the fragment of the field (the book, #frame-and-graph-assignment:",
    HELPERS + "# A path write replaces the fragment of the field (the book, #frame-and-graph-assignment:")

# PW-REF-KIND / PW-REF-PLACE: the checked route and the native L2 one.
put("run", r"""    kind := lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot))
    if: (kind != 5 && kind != 6) || c.lmx_graph_reference_payload(g, kind, value, @ target) != 0""",
    r"""    kind := lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot))
    lmx_graph_pw_ref_line(g, kind, value)
    if: (kind != 5 && kind != 6) || c.lmx_graph_reference_payload(g, kind, value, @ target) != 0""")
put("run", r"""fn: lmx_graph_path_reference_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: kind; @: value) int
    @: cell void c.lmx_graph_reference_holding(g, kind, c.lmx_graph_reference_target(g, value))
""",
    r"""fn: lmx_graph_path_reference_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: kind; @: value) int
    @: cell void c.lmx_graph_reference_holding(g, kind, c.lmx_graph_reference_target(g, value))
    lmx_graph_pw_ref_line(g, kind, value)
""")

# PW-GROUP: a written group on the right side of a path write into a field of a kind other than 6.
put("run", r"""        if: kind != 1 && kind != 5 && kind != 6 && lmx_graph_scalar_pool(g, cell) = 0
            return: 4""",
    r"""        if: kind != 6 && lmx_graph_written_group(g, c.lmx_graph_get_in(g, statement, 2U)) != 0
            c.fprintf(c.stderr, "PW-GROUP %d\n", kind)
        ---
        if: kind != 1 && kind != 5 && kind != 6 && lmx_graph_scalar_pool(g, cell) = 0
            return: 4""")

# PW-INT-BEGIN / PW-INT-END: the int branch of a path write.
put("run", r"""    status := lmx_graph_eval_number(g, code, c.lmx_graph_get_in(g, statement, 2U), @ number)
    if: status != 0
        return: status
    if: name != 0 && mode = 0
        return: lmx_graph_place_store_int(g, code, token, number)""",
    r"""    if: name = 0
        lmx_graph_pw_begin(g, c.lmx_graph_get_in(g, statement, 2U))
    ---
    status := lmx_graph_eval_number(g, code, c.lmx_graph_get_in(g, statement, 2U), @ number)
    if: name = 0
        lmx_graph_pw_end(g, status)
    ---
    if: status != 0
        return: status
    if: name != 0 && mode = 0
        return: lmx_graph_place_store_int(g, code, token, number)""")

# PW-INT-VIA-NAMED: the value branch of lmx_graph_named_int.
put("run", r"""    if: value = 0
        return: 3
    return: c.lmx_graph_value_int(g, value, out)
end: lmx_graph_named_int""",
    r"""    if: value = 0
        return: 3
    status := c.lmx_graph_value_int(g, value, out)
    if: status = 0 && c.lmx_graph_kind(g, value) != 1 && c.lmx_graph_kind(g, value) != 3
        lmx_graph_pw_via(g, 1, value)
    ---
    return: status
end: lmx_graph_named_int""")

# PW-INT-VIA-PATH: a path or an index read by lmx_graph_eval_number.
put("run", r"""    if: count = 3U && (word = state\w_deref || word = state\w_index)
        status := lmx_graph_eval_value(g, scope, raw, @ value)
        if: status != 0
            return: status
        return: c.lmx_graph_value_int(g, value, out)""",
    r"""    if: count = 3U && (word = state\w_deref || word = state\w_index)
        status := lmx_graph_eval_value(g, scope, raw, @ value)
        if: status != 0
            return: status
        status := c.lmx_graph_value_int(g, value, out)
        if: status = 0 && c.lmx_graph_kind(g, value) != 1
            lmx_graph_pw_via(g, 2, value)
        ---
        return: status""")

# PW-INT-VIA-FOREIGN / PW-INT-RESULT: lmx_graph_result_int.
put("run", r"""fn: lmx_graph_result_int (c.LmxGraph@: g; c.LmxWalkValue@: value; int@: out) int
    if: value = 0 || out = 0 || value\present = 0
        return: 5
    if: value\kind = c.LMX_WALK_VALUE_FOREIGN
        if: c.lmx_graph_value_int(g, value\ref, out) != 0
            return: 4
        return: 0
    if: value\kind != c.LMX_WALK_VALUE_NUMBER || c.lmx_type_base(value\type) != c.LMX_TYPE_INT
        return: 4""",
    r"""fn: lmx_graph_result_int (c.LmxGraph@: g; c.LmxWalkValue@: value; int@: out) int
    if: value = 0 || out = 0 || value\present = 0
        lmx_graph_pw_result(g, 5)
        return: 5
    if: value\kind = c.LMX_WALK_VALUE_FOREIGN
        if: c.lmx_graph_value_int(g, value\ref, out) != 0
            lmx_graph_pw_result(g, 4)
            return: 4
        lmx_graph_pw_result(g, 0)
        return: 0
    if: value\kind != c.LMX_WALK_VALUE_NUMBER || c.lmx_type_base(value\type) != c.LMX_TYPE_INT
        lmx_graph_pw_result(g, 4)
        return: 4""")

# --- l2_graph_tool.lm2: PW-EMIT-INT at translation ---
put("tool", r"""    status := lm_graph_emit_number(g, f, code, statement, 2U, temps, decl_names, decl_slots, decl_n, @ value)
    if: status != 0
        return: status
    if: name = 0 && raw != 0""",
    r"""    if: name = 0
        @: pw_raw void c.lmx_graph_get_in(g, statement, 2U)
        int: pw_kind (cast: (int) c.lmx_graph_kind(g, pw_raw))
        int: pw_named (cast: (int) (c.lmx_graph_name_of(g, pw_raw) != 0))
        int: pw_count (cast: (int) c.lmx_graph_count((cast: (c.Lmx@) pw_raw)))
        c.fprintf(c.stderr, "PW-EMIT-INT %d %d %d %d\n", pw_kind, pw_named, pw_count, raw)
    ---
    status := lm_graph_emit_number(g, f, code, statement, 2U, temps, decl_names, decl_slots, decl_n, @ value)
    if: status != 0
        return: status
    if: name = 0 && raw != 0""")

dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
names = {"run": "lmx_graph_run.lm2", "tool": "l2_graph_tool.lm2"}
for key, name in names.items():
    io.open(dst / name, "w", encoding="utf-8", newline="").write(text[key])
# The builder of the published tree (cacc5edb), as pwn01 and s2k04 had it over the S3 stage.
(dst / "l2_graph_build.lm2").write_bytes((repo / "selfbuild/src/l2src/l2_graph_build.lm2").read_bytes())
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = 0
for i, row in enumerate(lines):
    for name in names.values():
        rel = ("src/l2src/" + name).encode()
        if row.endswith(b"  " + rel):
            lines[i] = hashlib.sha256((dst / name).read_bytes()).hexdigest().encode() + b"  " + rel
            done += 1
if done != 2:
    raise SystemExit("inputs.sha256: %d rows" % done)
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for name in sorted(names.values()):
    print(hashlib.sha256((dst / name).read_bytes()).hexdigest()[:16], name)
print(hashlib.sha256((out / "inputs.sha256").read_bytes()).hexdigest()[:16], "inputs.sha256")
