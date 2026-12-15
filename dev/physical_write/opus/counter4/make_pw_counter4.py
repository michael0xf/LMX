r"""opus, 2026-11-30: the fourth counter of the physical write, pwn04 (the second design,
dev/physical_write/opus/DESIGN-PHYSICAL-WRITE-2.md, draft 5, section 2.3; Fable 9.19, point 4). The same base as pwn03:
the published kernel (17ef30dab, run ea55840d) and the published emitter (242bc66d). One stderr line where a written
group is read as an expression today although its field is a declaration form -- the reading the design changes in
lmx_graph_group_expression. Nothing else changes; the verdicts of the counter run are no evidence, only the printed
lines are used.

Lines (each "PW4-<tag>" on stderr; the run logs of the graph set and the self-tests keep it):
    PW4-DECL s h   lmx_graph_group_expression answers 1 for the group, and its field (through unnamed one-field groups)
                   is a declaration form (lmx_graph_declaration_name != 0) with the head h; s names the site:
                   1 lmx_graph_eval_value, 2 lmx_graph_eval_record (kernel, at run);
                   3 lm_graph_emit_record, 4 lm_graph_emit_operand (emitter, at translation)

    python -I make_pw_counter4.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{lmx_graph_run,l2_graph_tool,l2_graph_build}.lm2 and OUT_DIR/inputs.sha256 (the published
one, with the rows of the two changed modules); REPO is not changed.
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


def helper(prefix, name):
    return r"""# ---- The counter pwn04 (dev/physical_write/opus/counter4/make_pw_counter4.py): not product code ----------------
# PW4-DECL s h: the group raw is read as an expression today, and its field (through unnamed one-field groups) is a
# declaration form with the head h; s names the site. Each C call takes variables only.
fn: NAME (c.LmxGraph@: g; c.Lmx@: scope; @: raw; int: site) int
    @: inner void raw
    char@: head 0
    int: today 0
    if: c.lmx_graph_kind(g, raw) != 4 || c.lmx_graph_name_of(g, raw) != 0
        return: 0
    today := PREFIXlmx_graph_group_expression(g, scope, raw)
    if: today = 0
        return: 0
    while: c.lmx_graph_kind(g, inner) = 4 && c.lmx_graph_name_of(g, inner) = 0 && c.lmx_graph_count((cast: (c.Lmx@) inner)) = 1U
        inner := c.lmx_graph_get_in(g, (cast: (c.Lmx@) inner), 0U)
    ---
    if: c.lmx_graph_kind(g, inner) != 4 || c.lmx_graph_name_of(g, inner) = 0
        return: 0
    if: c.lmx_graph_declaration_name(g, inner) = 0
        return: 0
    head := c.lmx_graph_name_of(g, inner)
    c.fprintf(c.stderr, "PW4-DECL %d %s\n", site, head)
    return: 0
end: NAME

""".replace("NAME", name).replace("PREFIX", prefix)


# --- lmx_graph_run.lm2: the helper before lmx_graph_group_expression; sites 1 and 2 ---
put("run", "fn: lmx_graph_group_expression (c.LmxGraph@: g; c.Lmx@: scope; @: raw) int\n",
    helper("", "lmx_graph_pw4_decl") + "fn: lmx_graph_group_expression (c.LmxGraph@: g; c.Lmx@: scope; @: raw) int\n")
put("run", r"""            if: kind = 4 && lmx_graph_group_expression(g, scope, raw) != 0
                expression := (cast: (c.Lmx@) raw)""",
    r"""            if: kind = 4
                lmx_graph_pw4_decl(g, scope, raw, 1)
            if: kind = 4 && lmx_graph_group_expression(g, scope, raw) != 0
                expression := (cast: (c.Lmx@) raw)""")
put("run", r"""        if: word = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 1U && lmx_graph_group_expression(g, scope, raw) != 0
            return: lmx_graph_eval_record(g, scope, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U), out)""",
    r"""        if: word = 0
            lmx_graph_pw4_decl(g, scope, raw, 2)
        if: word = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 1U && lmx_graph_group_expression(g, scope, raw) != 0
            return: lmx_graph_eval_record(g, scope, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U), out)""")

# --- l2_graph_tool.lm2: the helper before lm_graph_emit_record; sites 3 and 4 ---
put("tool", "fn: lm_graph_emit_record (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: holder; size_t: index; ",
    helper("c.", "lm_graph_pw4_decl") +
    "fn: lm_graph_emit_record (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: holder; size_t: index; ")
put("tool", r"""        if: word = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 1U && c.lmx_graph_group_expression(g, scope, raw) != 0
            return: lm_graph_emit_record(g, f, scope, (cast: (c.Lmx@) raw), 0U, temps, decl_names, decl_slots, decl_n, temp)""",
    r"""        if: word = 0
            lm_graph_pw4_decl(g, scope, raw, 3)
        if: word = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 1U && c.lmx_graph_group_expression(g, scope, raw) != 0
            return: lm_graph_emit_record(g, f, scope, (cast: (c.Lmx@) raw), 0U, temps, decl_names, decl_slots, decl_n, temp)""")
put("tool", r"""    if: kind = 4 && c.lmx_graph_group_expression(g, scope, raw) != 0
        expression := (cast: (c.Lmx@) raw)""",
    r"""    if: kind = 4
        lm_graph_pw4_decl(g, scope, raw, 4)
    if: kind = 4 && c.lmx_graph_group_expression(g, scope, raw) != 0
        expression := (cast: (c.Lmx@) raw)""")

dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
names = {"run": "lmx_graph_run.lm2", "tool": "l2_graph_tool.lm2"}
for key, name in names.items():
    io.open(dst / name, "w", encoding="utf-8", newline="").write(text[key])
# The builder of the published tree, as pwn02, pwn03 and s2k04 had it over the S3 stage.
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
for name in sorted(list(names.values()) + ["l2_graph_build.lm2"]):
    print(hashlib.sha256((dst / name).read_bytes()).hexdigest()[:16], name)
print(hashlib.sha256((out / "inputs.sha256").read_bytes()).hexdigest()[:16], "inputs.sha256")
