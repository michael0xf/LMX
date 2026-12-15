"""opus, 2026-11-29: the S2 fix of the binding buffers of lmx_graph_eval_structural (Fable, section 25; Codex,
LMX-OPUS-S2-NULL-PARENT-ACTUAL-REGRESSION-20261129-01). A Structure with parent 0 called with an actual has DATA 0:
the formal width is 0 and the record has one actual, and lmx_graph_pair_structural clears count + 1 entries of
bindings, a buffer of width + 1 entries -- a write past the block (0xC0000374 at the free). The structural diagnosis
already sizes the same buffers by the larger of the width and the count of actuals; the launch takes the same room. The
width keeps its other use (the roots over the admitted values).

    python -I make_s2_fix.py REPO OUT_DIR
writes OUT_DIR/src/l2src/lmx_graph_run.lm2, OUT_DIR/inputs.sha256 (REPO's with the row of the module) and
OUT_DIR/s2-fix.patch; REPO is not changed.
"""
import difflib
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
REL = "selfbuild/src/l2src/lmx_graph_run.lm2"
base = io.open(repo / REL, encoding="utf-8", newline="").read()
text = base


def rep(old, new):
    global text
    n = text.count(old)
    if n != 1:
        raise SystemExit("not unique (%d): %r" % (n, old[:90]))
    text = text.replace(old, new)


start = text.index("fn: lmx_graph_eval_structural (")
end = text.index("end: lmx_graph_eval_structural\n", start)
body = text[start:end]
old_decl = "    size_t: width 0U\n"
old_alloc = """    width := lmx_graph_formal_width(g, data)
    values := (cast: (c.LmxWalkValue@) c.calloc(width + 1U, c.sizeof(c.LmxWalkValue)))
    bindings := (cast: (size_t@) c.calloc(width + 1U, sizeof(size_t)))
"""
new_alloc = """    width := lmx_graph_formal_width(g, data)
    # The buffers take one entry per input and one per actual, as in the structural diagnosis: the pairs clear an entry
    # per actual (lmx_graph_pair_structural), and data 0 -- a Structure with no parent -- have no input at all.
    room := width
    if: room < count
        room := count
    values := (cast: (c.LmxWalkValue@) c.calloc(room + 1U, c.sizeof(c.LmxWalkValue)))
    bindings := (cast: (size_t@) c.calloc(room + 1U, sizeof(size_t)))
"""
if body.count(old_decl) != 1 or body.count(old_alloc) != 1:
    raise SystemExit("eval_structural: anchors not unique")
body = body.replace(old_decl, old_decl + "    size_t: room 0U\n").replace(old_alloc, new_alloc)
text = text[:start] + body + text[end:]

# The need of lmx_graph_pair_structural, in its comment (Fable, section 26, a recommendation): the next caller sizes the
# buffers the same way.
rep("""# refused at admission. 0, or 4 without memory; at run 0 also the answer of a description that gives no value; at run 1
# also the answer of an evaluation or of a reception.
fn: lmx_graph_pair_structural (""",
"""# refused at admission. 0, or 4 without memory; at run 0 also the answer of a description that gives no value; at run 1
# also the answer of an evaluation or of a reception. values and bindings are the caller's buffers of max(w, n) + 1
# entries each, w the formal width of data and n the count of actuals: bindings is cleared for n + 1 entries before the
# binding, and data with no input -- data 0 among them -- take an actual too (lmx_graph_eval_structural,
# lmx_graph_structural_diagnosis).
fn: lmx_graph_pair_structural (""")

dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
io.open(dst / "lmx_graph_run.lm2", "w", encoding="utf-8", newline="").write(text)
digest = hashlib.sha256(text.encode("utf-8")).hexdigest().encode()
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = 0
for i, line in enumerate(lines):
    if line.endswith(b"  src/l2src/lmx_graph_run.lm2"):
        lines[i] = digest + b"  src/l2src/lmx_graph_run.lm2"
        done += 1
if done != 1:
    raise SystemExit("inputs.sha256: row not found")
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
patch = difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + REL, "b/" + REL)
io.open(out / "s2-fix.patch", "w", encoding="utf-8", newline="").write("".join(patch))
print("written", out, digest[:16].decode())
