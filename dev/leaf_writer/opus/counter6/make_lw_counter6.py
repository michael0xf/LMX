r"""opus, 2026-11-30: the counter pwn06 of the general leaf writer (dev/leaf_writer/opus/DESIGN-LEAF-WRITER.md, section 9;
Fable's review, section 7). Over the published base (17ef30dab; builder cacc5edb). Only stderr lines of the builder;
nothing else changes; the verdicts of the counter run are no evidence.

Lines, one per declaration the builder meets whose head is a primitive receiver of the profile
(lmx_graph_primitive_receiver; the C spellings c.* included):
    LW-LEAF h n         the builder made a leaf today (lm_graph_build_typed_place or lm_graph_build_place); n is the
                        number of active fields of the declaration (1: no value, 2: one value)
    LW-RECORD h n form  the builder kept the declaration as its written record; form of the value field: none (n = 1),
                        int (an integral literal), float (a floating literal), char (a character literal), name (a word
                        or a path), group (a field that is no atom), many (n > 2)

    python -I make_lw_counter6.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{l2_graph_build,lmx_graph_run,l2_graph_tool}.lm2 and OUT_DIR/inputs.sha256; REPO is not changed.
"""
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
SRC = repo / "selfbuild/src/l2src/l2_graph_build.lm2"
BASE = "cacc5edbb855b819"
text = io.open(SRC, encoding="utf-8", newline="").read()
h = hashlib.sha256(text.encode("utf-8")).hexdigest()
if not h.startswith(BASE):
    raise SystemExit("builder: base %s, expected %s" % (h[:16], BASE))


def put(old, new):
    global text
    n = text.count(old)
    if n != 1:
        raise SystemExit("not unique (%d): %r" % (n, old[:90]))
    text = text.replace(old, new)


HELPER = r"""# ---- The counter pwn06 (dev/leaf_writer/opus/counter6/make_lw_counter6.py): not product code ----------------------
# The form of the value field of a primitive declaration fr with head head; leaf 1 when the builder made a leaf.
fn: lm_graph_lw_line (c.LmP0Frame@: fr; char@: head; int: leaf) int
    c.LmP0Field@: f1 0
    c.LmP0Field@: f2 0
    c.LmP0Text@: literal 0
    const: (char@: bytes 0)
    size_t: n 0U
    size_t: len 0U
    size_t: i 0U
    int: dot 0
    if: fr = 0 || head = 0 || fr\body = 0 || c.lmx_graph_primitive_receiver(head) = 0
        return: 0
    n := lm_graph_count_active(lm_graph_p0_body(fr))
    if: leaf != 0
        c.fprintf(c.stderr, "LW-LEAF %s %d\n", head, (cast: (int) n))
        return: 0
    if: n = 1U
        c.fprintf(c.stderr, "LW-RECORD %s 1 none\n", head)
        return: 0
    if: n > 2U
        c.fprintf(c.stderr, "LW-RECORD %s %d many\n", head, (cast: (int) n))
        return: 0
    if: n = 0U
        return: 0
    f1 := lm_graph_next_active(lm_graph_p0_first(lm_graph_p0_body(fr)))
    if: f1 = 0
        return: 0
    f2 := lm_graph_next_active(lm_graph_p0_next(f1))
    if: f2 = 0 || f2\value = 0 || f2\value\kind != c.LM_P0_NODE_ATOM
        c.fprintf(c.stderr, "LW-RECORD %s 2 group\n", head)
        return: 0
    literal := lm_graph_p0_atom(lm_graph_p0_value(f2))
    bytes := lm_graph_p0_data(literal)
    len := lm_graph_p0_length(literal)
    if: bytes = 0 || len = 0U
        c.fprintf(c.stderr, "LW-RECORD %s 2 name\n", head)
        return: 0
    if: bytes[0] = 39
        c.fprintf(c.stderr, "LW-RECORD %s 2 char\n", head)
        return: 0
    i := 0U
    if: bytes[0] = 45 && len > 1U
        i := 1U
    if: bytes[i] < 48 || bytes[i] > 57
        if: bytes[i] != 46
            c.fprintf(c.stderr, "LW-RECORD %s 2 name\n", head)
            return: 0
        ---
    ---
    while: i < len
        if: bytes[i] = 46
            dot := 1
        if: (bytes[i] = 101 || bytes[i] = 69) && (len < 2U || bytes[1] != 120)
            dot := 1
        i := i + 1U
    ---
    if: dot != 0
        c.fprintf(c.stderr, "LW-RECORD %s 2 float\n", head)
    else:
        c.fprintf(c.stderr, "LW-RECORD %s 2 int\n", head)
    ---
    return: 0
end: lm_graph_lw_line

"""

put("fn: lm_graph_build_typed_place (c.LmxGraph@: g; c.LmP0Frame@: fr; char@: head; @@: out) int\n",
    HELPER + "fn: lm_graph_build_typed_place (c.LmxGraph@: g; c.LmP0Frame@: fr; char@: head; @@: out) int\n")
put(r"""            status := lm_graph_build_typed_place(g, frame, head, @ value)
            if: status != 0
                return: status
            if: value != 0
                out[0] := value
                return: 0
            ---
            value := lm_graph_build_place(g, frame)
            if: value != 0
                out[0] := value
                return: 0
            ---
        ---""", r"""            status := lm_graph_build_typed_place(g, frame, head, @ value)
            if: status != 0
                return: status
            if: value != 0
                lm_graph_lw_line(frame, head, 1)
                out[0] := value
                return: 0
            ---
            value := lm_graph_build_place(g, frame)
            if: value != 0
                lm_graph_lw_line(frame, head, 1)
                out[0] := value
                return: 0
            ---
            lm_graph_lw_line(frame, head, 0)
        ---""")

dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
io.open(dst / "l2_graph_build.lm2", "w", encoding="utf-8", newline="").write(text)
# The published kernel and emitter: the S3 stage holds older ones, and the published inputs.sha256 names these
# (pwn05 stopped at the stage verification without the emitter).
for name in ("lmx_graph_run.lm2", "l2_graph_tool.lm2"):
    (dst / name).write_bytes((repo / "selfbuild/src/l2src" / name).read_bytes())
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = 0
rel = b"src/l2src/l2_graph_build.lm2"
for i, row in enumerate(lines):
    if row.endswith(b"  " + rel):
        lines[i] = hashlib.sha256((dst / "l2_graph_build.lm2").read_bytes()).hexdigest().encode() + b"  " + rel
        done += 1
if done != 1:
    raise SystemExit("inputs.sha256: %d rows" % done)
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for name in ("l2_graph_build.lm2", "lmx_graph_run.lm2", "l2_graph_tool.lm2"):
    print(hashlib.sha256((dst / name).read_bytes()).hexdigest()[:16], name)
print(hashlib.sha256((out / "inputs.sha256").read_bytes()).hexdigest()[:16], "inputs.sha256")
