"""SOL-SONNET-DENSE-LITERAL-EMIT-20261204-10: the generated image keeps the numbers of a described dense Array.

Copies l2_graph_tool.lm2 of tree-typed-expression-release-draft into work/ (beside this script), edits the copy and
writes dense.patch with paths relative to that tree. The tree is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_dense.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-dense-literal-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-typed-expression-release-draft"
NAME = "src/l2src/l2_graph_tool.lm2"
base = (TREE / NAME).read_bytes().decode("utf-8")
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


HELPER = """# The numbers a described dense Array holds, written into the Array the generated code has just made (local l2_arr<id>):
# each element's own C literal (lmx_graph_scalar_typed_text), read back and stored by the writer of a leaf, which takes the
# element's row from the Array's pool -- no bytes are copied. An element that is not a present value of a leaf row -- a
# Structure, an address, absence -- is left as the constructor made it. 0; 1 for a number without a literal or no memory.
fn: lm_graph_emit_dense_numbers (c.LmxGraph@: g; c.FILE@: f; c.LmxArray@: dense; size_t: count; size_t: id) int
    c.LmxGraphEmitScratch: name_storage
    char@: spelled (cast: (char@) name_storage~returned)
    c.Lmx@: row 0
    @: element 0
    char@: source_word 0
    size_t: size 0U
    size_t: j 0U
    int: declared 0
    while: j < count
        element := c.lmx_array_cell_in((cast: (c.LmxArena@) g~arena), dense, j)
        if: element = 0
            return: 1
        if: c.lmx_graph_kind(g, element) != 4 && c.lmx_graph_leaf_read(g, element, @ row, @ size) = 0 && c.lmx_graph_leaf_kind(row) = 1 && c.lmx_graph_leaf_absent(row) = 0
            if: c.lmx_graph_scalar_typed_text(g, element, @ source_word, spelled, 64U) != 0
                return: 1
            if: declared = 0
                c.fprintf(f, "        LmxScalarLiteral: l2_elit%zu~n        @: LmxScalarLiteral l2_elitp%zu @ l2_elit%zu~n", id, id, id)
                declared := 1
            ---
            c.fputs("        if: lmx_graph_literal_read(", f)
            lm_graph_emit_quoted(f, spelled)
            c.fprintf(f, ", %zuU, @ l2_elit%zu) != 0~n            return: 1~n", (cast: (size_t) c.strlen(spelled)), id)
            c.fprintf(f, "        if: lmx_graph_leaf_store_literal(l2_g, lmx_array_cell_in(arena, l2_arr%zu, %zuU), @ l2_elit%zu) != 0~n            return: 1~n", id, j, id)
            c.fprintf(f, "        c.free((cast: (@: void) l2_elitp%zu~text))~n", id)
        ---
        j := j + 1U
    ---
    return: 0
end: lm_graph_emit_dense_numbers

"""

marker = real("# One temporary source-address map covers the emitted graph")
at = text.index(marker)
text = text[:at] + real(HELPER) + text[at:]

edit("""                # The instance of a described element (an Array of double, of an address, of a model): the generated code builds it by the same
                # constructor, over the TypeRef and the length; the elements are written by the program, as for an Array declared without a value.
""", """                # The instance of a described element (an Array of double, of an address, of a model): the generated code builds it by the same
                # constructor, over the TypeRef and the length. The numbers it holds -- a literal the builder wrote -- are written again
                # (lm_graph_emit_dense_numbers); other elements are the constructor's.
""")
edit("""                if: dense~parent != 0
                    status := lm_graph_emit_node(g, f, (cast: (@) dense~parent), map, next, @ target)
""", """                if: status = 0
                    status := lm_graph_emit_dense_numbers(g, f, dense, dense_payload~size, id)
                if: status != 0
                    return: 1
                ---
                if: dense~parent != 0
                    status := lm_graph_emit_node(g, f, (cast: (@) dense~parent), map, next, @ target)
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "dense.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
