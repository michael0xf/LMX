"""297: the image rebuilds a typed place by its saved SOURCE row (l2_graph_tool.lm2) and the two additive exports.

    python patch_297_tool.py <package-root>
"""
import io
import sys
from pathlib import Path


def main():
    root = Path(sys.argv[1])

    def patch(rel, pairs):
        path = root / "out" / rel
        text = io.open(path, "r", encoding="utf-8", newline="").read()
        for old, new in pairs:
            if text.count(old) != 1:
                raise SystemExit("%s: expected once, found %d: %r" % (rel, text.count(old), old[:70]))
            text = text.replace(old, new)
        io.open(path, "w", encoding="utf-8", newline="").write(text)

    patch("selfbuild/src/l2src/l2_graph_tool.lm2", [
        (r'''fn: lm_graph_emit_node (c.LmxGraph@: g; c.FILE@: f; @: value; c.LmxCopyMap@: map; size_t@: next; size_t@: out) int
    int: kind (cast: (int) c.lmx_graph_kind(g, value))
    c.Lmx@: inner 0
    @: field void 0
    char@: text 0
''', r'''fn: lm_graph_emit_node (c.LmxGraph@: g; c.FILE@: f; @: value; c.LmxCopyMap@: map; size_t@: next; size_t@: out) int
    int: kind (cast: (int) c.lmx_graph_kind(g, value))
    c.Lmx@: inner 0
    @: field void 0
    char@: text 0
    char@: source_word 0
'''),
        (r'''    # G2.1: a typed number (a value cell of a literal row) is made again from its canonical spelling by the one reader
    # of number spellings, lmx_graph_number -- the same type and value.
    if: kind = 0 && c.lmx_graph_scalar_text(g, value, spelled, 64U) = 0
''', r'''    # A typed place -- a named value cell of a catalog row with an inline NUMBER target, `size_t: n 0U` -- is made again
    # by the declared entry with the row of its saved SOURCE: the same row, ABI and value (lmx_graph_number_in).
    if: kind = 0 && c.lmx_graph_name_of(g, value) != 0 && c.lmx_graph_scalar_typed_text(g, value, @ source_word, spelled, 64U) = 0
        c.fprintf(f, "        if: lmx_graph_number_in(l2_g, ")
        lm_graph_emit_quoted(f, spelled)
        c.fprintf(f, ", %zuU, ", (cast: (size_t) c.strlen(spelled)))
        lm_graph_emit_quoted(f, source_word)
        c.fprintf(f, ", @ l2_gv%zu) != 0\n            return: 1\n", id)
        scalar := 1
    # G2.1: a typed number (a bare value cell of a literal row) is made again from its canonical spelling by the one
    # reader of number spellings, lmx_graph_number -- the same type and value.
    if: kind = 0 && scalar = 0 && c.lmx_graph_scalar_text(g, value, spelled, 64U) = 0
'''),
    ])
    patch("selfbuild/tools/build.lm2", [
        (r'''    char@@: graph_names c.calloc(112U, sizeof(char@))
''', r'''    char@@: graph_names c.calloc(114U, sizeof(char@))
'''),
        (r'''    graph_names[111] := "lmx_native_install"
''', r'''    graph_names[111] := "lmx_native_install"
    graph_names[112] := "lmx_graph_number_in"
    graph_names[113] := "lmx_graph_scalar_typed_text"
'''),
        (r'''    if: bld_machine_module(rec, fe, src, base, out, res, "lmx_graph", graph_names, 112, 1) != 0
''', r'''    if: bld_machine_module(rec, fe, src, base, out, res, "lmx_graph", graph_names, 114, 1) != 0
'''),
    ])
    print("l2_graph_tool.lm2 and build.lm2 patched")


if __name__ == "__main__":
    main()
