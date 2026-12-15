"""SOL-SONNET-EMITTER-BUILD-20261204-17: wire the shared machine module l2_graph_emit into the s5 build.

Copies tools/build.lm2 of the checkout into work/ (beside this script), edits the copy and writes build.patch with
paths relative to the repository root. The checkout is only read.

    python -I -B apply_build.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-opened-admission-sonnet/EMITTER-BUILD"
NAME = "dev/pointer_forms/sonnet/s5/tools/build.lm2"
base = (ROOT / NAME).read_bytes().decode("utf-8")
text = base
eol = "\r\n" if "\r\n" in text else "\n"
B = chr(92)


def edit(old, new):
    global text
    old, new = old.replace("\n", eol), new.replace("\n", eol)
    found = text.count(old)
    if found != 1:
        raise SystemExit("expected one %r, found %d" % (old[:90], found))
    text = text.replace(old, new)


# 1. The runtime stage: the emitter is a machine module translated after the interpreter, whose generated header it
# predefs. header 0: its prototypes are the maintained src/l2src/l2_graph_emit.h.lm1, which the interpreter predefs
# before the emitter exists in the stage.
edit("""    if: bld_machine_module(rec, fe, src, base, out, res, "lmx_graph_run", graph_run_names, 108, 1) != 0
        return: 1
""", """    if: bld_machine_module(rec, fe, src, base, out, res, "lmx_graph_run", graph_run_names, 108, 1) != 0
        return: 1
    # The emitter of a program over the clean graph, shared by the graph tool and `sys%stranslate`: part of the runtime
    # object. Its header l2_graph_emit.h.lm1 is maintained beside it, not generated (header 0).
    char@@: graph_emit_names c.calloc(4U, sizeof(char@))
    if: graph_emit_names = 0
        return: 1
    graph_emit_names[0] := "lm_graph_emit_program"
    graph_emit_names[1] := "lm_graph_translate_body"
    graph_emit_names[2] := "lm_graph_emit_quoted_bytes"
    graph_emit_names[3] := "lm_graph_dump_text"
    if: bld_machine_module(rec, fe, src, base, out, res, "l2_graph_emit", graph_emit_names, 4, 0) != 0
        return: 1
""" % B)

# 2. The one translation unit of the driver: after the modules the emitter calls (graph, run, copy map, source names).
one = 'predef: ' + B + '"l2src/lmx_source_names.lm1' + B + '"' + B + 'n'
two = 'predef: ' + B + '"l2src/l2_graph_emit.lm1' + B + '"' + B + 'n'
edit(one, one + two)

# 3. The graph tool no longer defines the emitter: it keeps only its command line's two exports and links driver.o.
edit("""    names[0] := "lm_graph_main"
    names[1] := "lm_graph_emit_program"
    names[2] := "lm_graph_run_file"
    if: bld_machine_module(rec, fe, src, base, out, res, "l2_graph_tool", names, 3, 1) != 0
""", """    names[0] := "lm_graph_main"
    names[1] := "lm_graph_run_file"
    if: bld_machine_module(rec, fe, src, base, out, res, "l2_graph_tool", names, 2, 1) != 0
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "build.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])

# The proposed header of the three exports that exist today, in the L1 spelling of the generated headers.
header = '''# The prototypes of the shared emitter l2_graph_emit.lm2 (a machine module, L2 section 20), maintained by hand: the
# interpreter predefs them before the emitter is translated. Keep them equal to the module's definitions.
include: "<stddef.h>" "<stdio.h>"
predef: "l2src/lmx_arena.h.lm1"
predef: "l2src/lmx_types.h.lm1"
predef: "l2src/lmx_graph.h.lm1"

prototype:
    fn: lm_graph_emit_program (@: LmxGraph g; @: Lmx root; const: @(char out_path); int: forced; int: check_root; int: runs; const: @(char entry)) int
    sub: lm_graph_emit_quoted_bytes (@: FILE f; @: char text; size_t: count; int: single_line)
    fn: lm_graph_dump_text (@: LmxGraph g; @: Lmx root) @: char
    # lm_graph_translate_body: add its prototype with its definition.
end: prototype
'''
(HERE / "l2_graph_emit.h.lm1.proposed").write_bytes(header.encode("utf-8"))
(HERE / "NEW-FILES.lines").write_bytes(b"src/l2src/l2_graph_emit.lm2\nsrc/l2src/l2_graph_emit.h.lm1\n")
