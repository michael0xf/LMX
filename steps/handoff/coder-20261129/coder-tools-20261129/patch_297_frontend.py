"""297 (331/333/334): the hosted machine path knows a typed ready cell at a statement's head as the place of its row
holding its literal -- the form 2 of an int place (`int: name 5`, lm_graph_build_place), with the row's type word.

    python patch_297_frontend.py <package-root>

Only selfbuild/src/l2src/l2_frontend_graph.lm2 of the package changes:
  - lm_compiler_graph_declaration: kind 0 with a slot name, proved by lmx_graph_scalar_typed_text, answers 2 with the
    row's type word (lm_compiler_graph_typed_word, new);
  - lm_compiler_graph_block: in the form 2 branch a kind 0 cell writes its own literal (lm_compiler_graph_typed_out, new);
    an int place keeps its `%d`.
lm_compiler_graph_collect reads type_out as it is and does not change.

Revision 2 (339): the inner `if:` of the typed branch is closed by its own tail cutter before the outer `else:` -- a
source level decreases one step at a time (P0 error 13 at 1042:13 took FEH02 on revision 1, sha 179e0937...).
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "out/selfbuild/src/l2src/l2_frontend_graph.lm2"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("anchor found %d times: %r" % (text.count(old), old[:80]))
        text = text.replace(old, new)

    for name in ("lm_compiler_graph_typed_word (", "lm_compiler_graph_typed_out ("):
        if name in text:
            raise SystemExit("already patched: " + name)

    # 1. The comment of the declaration forms and the helper that proves a typed ready cell.
    rep(r'''# Is the field i of block a declaration of an own place, and of which form? 1 an int place without a value (`int:
# name`), 2 an int place holding a literal (`int: name 5`), 3 a place `T: name [value]` (T a C scalar word, int with a
''', r'''# The type word of a typed ready cell: the row its exact SOURCE description names (lmx_graph_scalar_typed_text proves
# the row and the literal the cell holds), when that row is a C scalar a place is written with (lm_compiler_graph_scalar).
# 1 and the word in type_out[0]; 0 for any other value -- the kind 0 of a cell alone declares nothing.
fn: lm_compiler_graph_typed_word (c.LmxGraph@: g; @: value; char@@: type_out) int
    char@: spelled (cast: (char@) c.calloc(64U, 1U))
    char@: word 0
    int: status 1
    if: spelled != 0
        status := c.lmx_graph_scalar_typed_text(g, value, @ word, spelled, 64U)
    c.free((cast: (@) spelled))
    if: status != 0 || lm_compiler_graph_scalar(word) = 0
        return: 0
    type_out[0] := word
    return: 1
end: lm_compiler_graph_typed_word

# Is the field i of block a declaration of an own place, and of which form? 1 an int place without a value (`int:
# name`), 2 a ready cell holding a literal -- an int place (`int: name 5`) or a typed place of its row (`size_t: name
# 0U`: its type word is the row's, lm_compiler_graph_typed_word) --, 3 a place `T: name [value]` (T a C scalar word, int with a
''')

    # 2. The declaration itself.
    rep(r'''        if: kind = 3
            return: 1
        return: 2
    if: kind != 4
        return: 0
    decl := (cast: (c.Lmx@) value)
    head := c.lmx_graph_name_of(g, value)
    n := c.lmx_graph_count(decl)
    if: head = 0
        return: 0
    # A door name's role is its C declaration's, whatever the actuals (CODEX-OPUS-341-DOOR-HEAD-REPLY).
''', r'''        if: kind = 3
            return: 1
        return: 2
    # A typed ready cell named at its cell (`size_t: name 0U`, lm_graph_build_typed_place): the place of its row holding
    # that literal, the form 2 of an int place with the row's type word -- only what lmx_graph_scalar_typed_text proves.
    if: kind = 0 && c.lmx_graph_slot_name(g, block, i) != 0 && lm_compiler_graph_typed_word(g, value, type_out) != 0
        name_out[0] := c.lmx_graph_slot_name(g, block, i)
        return: 2
    if: kind != 4
        return: 0
    decl := (cast: (c.Lmx@) value)
    head := c.lmx_graph_name_of(g, value)
    n := c.lmx_graph_count(decl)
    if: head = 0
        return: 0
    # A door name's role is its C declaration's, whatever the actuals (CODEX-OPUS-341-DOOR-HEAD-REPLY).
''')

    # 3. The write of the typed ready cell, beside the canonical spelling of a typed number.
    rep(r'''    if: status = 0
        c.fputs(spelled, f)
    c.free((cast: (@) spelled))
    return: status

# The L1 of an expression of a machine function, read from the graph''', r'''    if: status = 0
        c.fputs(spelled, f)
    c.free((cast: (@) spelled))
    return: status

# The initializing write of an own place that is a typed ready cell (lm_compiler_graph_declaration, form 2): the literal
# the cell holds, in the canonical spelling of its row (lmx_graph_scalar_typed_text: `0U`, `65`), written where the
# declaration stands as the literal of an int place is. 0 written; 1 when the cell is no such place or there is no room.
fn: lm_compiler_graph_typed_out (c.LmxGraph@: g; c.FILE@: f; @: value; int: k; char@: name; int: level) int
    char@: spelled (cast: (char@) c.calloc(64U, 1U))
    char@: word 0
    int: status 1
    if: spelled != 0
        status := c.lmx_graph_scalar_typed_text(g, value, @ word, spelled, 64U)
    if: status = 0
        lm_compiler_graph_indent(f, level)
        lm_compiler_graph_place_cname(f, k, name)
        c.fprintf(f, ": %s\n", spelled)
    c.free((cast: (@) spelled))
    return: status
end: lm_compiler_graph_typed_out

# The L1 of an expression of a machine function, read from the graph''')

    # 4. The form 2 statement.
    rep(r'''        if: form = 2
            k := lm_compiler_graph_place_at(names, n, name)
            if: c.lmx_graph_value_int(g, raw, @ number) != 0
                return: lm_compiler_graph_refuse_at(src, fname, at[0], "an int place has no value")
            lm_compiler_graph_indent(f, level)
            lm_compiler_graph_place_cname(f, k0 + (cast: (int) k), name)
            c.fprintf(f, ": %d\n", number)
            i := i + 1U
            continue
''', r'''        if: form = 2
            k := lm_compiler_graph_place_at(names, n, name)
            if: c.lmx_graph_kind(g, raw) = 0
                # The typed ready cell writes its own literal, in the spelling of its row (lm_compiler_graph_typed_out).
                if: lm_compiler_graph_typed_out(g, f, raw, k0 + (cast: (int) k), name, level) != 0
                    return: lm_compiler_graph_refuse_at(src, fname, at[0], "a typed place of a machine function holds the literal of its row")
                ---
            else:
                if: c.lmx_graph_value_int(g, raw, @ number) != 0
                    return: lm_compiler_graph_refuse_at(src, fname, at[0], "an int place has no value")
                lm_compiler_graph_indent(f, level)
                lm_compiler_graph_place_cname(f, k0 + (cast: (int) k), name)
                c.fprintf(f, ": %d\n", number)
            ---
            i := i + 1U
            continue
''')

    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("l2_frontend_graph.lm2 patched")


if __name__ == "__main__":
    main()
