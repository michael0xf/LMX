"""297 kernel patch, revision 2 after the review 322: closed const parameters, the written u suffix is kept, l/ll stay
outside the declared entry, a non-number answers 2, the typed text knows the exact catalog SOURCE only.

    python patch_297_graph.py <package-root>
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "out/selfbuild/src/l2src/lmx_graph.lm2"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:80]))
        text = text.replace(old, new)

    # 1. The reader of number spellings takes the declared receiver; the former function is its wrapper.
    rep(r'''fn: lmx_graph_number (c.LmxGraph@: g; const: (char@: bytes); size_t: n; @@: out; int@: as_int) int
    char@: buf 0
''', r'''fn: lmx_graph_number_read (c.LmxGraph@: g; const: (char@: bytes); size_t: n; const: (char@: declared); @@: out; int@: as_int) int
    char@: buf 0
''')
    rep(r'''            if: d < 0 || v > ((cast: (ullong) c.ULLONG_MAX) - (cast: (ullong) d)) / (cast: (ullong) base)
                return: 3
            v := v * (cast: (ullong) base) + (cast: (ullong) d)
            i := i + 1U
        if: u = 0 && l = 0 && v <= (cast: (ullong) c.INT_MAX)
''', r'''            if: d < 0 || v > ((cast: (ullong) c.ULLONG_MAX) - (cast: (ullong) d)) / (cast: (ullong) base)
                if: declared != 0
                    return: 1
                ---
                return: 3
            ---
            v := v * (cast: (ullong) base) + (cast: (ullong) d)
            i := i + 1U
        # A declared receiver takes the written literal before any C99 type is chosen (lmx_graph_number_in). The
        # written u goes with it; l and ll are a C99 type chosen in writing and stay outside that entry.
        if: declared != 0
            if: l != 0
                return: 2
            ---
            return: lmx_graph_number_typed(g, declared, v, neg, u, out)
        ---
        if: u = 0 && l = 0 && v <= (cast: (ullong) c.INT_MAX)
''')
    rep(r'''        out[0] := cell
        return: 2
    buf := (cast: (char@) c.calloc(stop - body + 1U, 1U))
''', r'''        out[0] := cell
        return: 2
    # A floating spelling is no integral literal of a declared receiver: another form, not a refusal of range.
    if: declared != 0
        return: 2
    ---
    buf := (cast: (char@) c.calloc(stop - body + 1U, 1U))
''')
    rep(r'''    c.free((cast: (@) buf))
    if: cell = 0
        return: 3
    out[0] := cell
    return: 2

# The text of a value cell of a literal row (lmx_graph_number_kind)''', r'''    c.free((cast: (@) buf))
    if: cell = 0
        return: 3
    out[0] := cell
    return: 2

fn: lmx_graph_number (c.LmxGraph@: g; const: (char@: bytes); size_t: n; @@: out; int@: as_int) int
    return: lmx_graph_number_read(g, bytes, n, 0, out, as_int)
end: lmx_graph_number

# A number written where a receiver declares its type -- `size_t: n 3000000000U`, `unsigned: a 3U`, `char: c 65` --:
# the written literal is received by the row of the declared word before any C99 type is chosen, and boxed as a value
# cell of that row. The row must have an inline NUMBER target (a kernel scalar type, lmx_graph_scalar_type) and an
# integer ABI; a row that is FOREIGN only is not served here and keeps its written declaration. 0 and the value cell in
# out: the pool of the row's own ABI record, its context the FOREIGN kind and type, that ABI and the row's description
# as SOURCE (what lmx_graph_scalar_pool proves); 1 for an integral literal out of the range of the row; 2 when this is
# no integral literal of such a row (a name or any other text, a floating spelling, a spelling with l or ll, no such
# row, a row without a NUMBER target); 3 without memory or on an operational failure of the kernel.
fn: lmx_graph_number_in (c.LmxGraph@: g; const: (char@: bytes); size_t: n; const: (char@: declared); @@: out) int
    int: as_int 0
    int: status 0
    if: out = 0 || declared = 0
        return: 2
    out[0] := 0
    status := lmx_graph_number_read(g, bytes, n, declared, out, @ as_int)
    # The common reader answers 0 both for a text that is no number and for nothing else that reached a value: with
    # no cell made this is no literal of the row.
    if: status = 0 && out[0] = 0
        return: 2
    return: status
end: lmx_graph_number_in

# The written magnitude as a value cell of the row of type: the kernel receives the literal by the row's scalar type
# (lmx_walk_value_lit with the written u, lmx_walk_value_receive: its range is the kernel's), the received value takes
# the row's ABI and description, and lmx_graph_scalar_box copies its C object into a cell of that ABI. The answers are
# those of lmx_graph_number_in.
fn: lmx_graph_number_typed (c.LmxGraph@: g; const: (char@: type); ullong: magnitude; int: negative; int: usuf; @@: out) int
    @: source void 0
    const: (c.LmxScalarABI@: abi 0)
    int: ty 0
    int: status 0
    c.LmxWalkValue: literal
    c.LmxWalkValue: received
    c.LmxWalkValue: boxed
    if: out = 0
        return: 3
    out[0] := 0
    abi := lmx_graph_scalar_binding(lmx_graph_intern(type, c.strlen(type)), @ source)
    ty := lmx_graph_scalar_type(abi)
    if: abi = 0 || abi\integer_magnitude = 0 || ty = c.LMX_TYPE_NONE || ty = c.LMX_TYPE_FOREIGN
        return: 2
    if: c.lmx_walk_value_lit(@ literal, magnitude, usuf, negative) != c.LMX_WALK_OK
        return: 1
    status := c.lmx_walk_value_receive(@ literal, ty, @ received)
    if: status != c.LMX_WALK_OK
        if: status = c.LMX_WALK_THROWN + c.LMX_WALK_NAME_CONVERT
            return: 1
        ---
        return: 3
    ---
    received\scalar_abi := abi
    received\source_type := source
    if: lmx_graph_scalar_box((cast: (c.LmxArena@) g\arena), @ received, @ boxed) != c.LMX_WALK_OK
        return: 3
    out[0] := boxed\ref
    return: 0
end: lmx_graph_number_typed

# The word that names the SOURCE description of a value cell: the name of the catalog row whose payload it is exactly;
# 0 for any other description. A C spelling that shares the row's ABI is no such SOURCE.
fn: lmx_graph_scalar_source_word (@: description) char@
    const: (char@: names c.lmx_primitive_profile_names)
    size_t: at 0U
    size_t: i 0U
    if: description = 0
        return: 0
    while: i < c.lmx_primitive_profile_count
        if: (cast: (@) c.lmx_primitive_profile_row(i)) = description
            return: lmx_graph_intern(names + at, c.strlen(names + at))
        at := at + c.strlen(names + at) + 1U
        i := i + 1U
    ---
    return: 0
end: lmx_graph_scalar_source_word

# The text of a typed place: a value cell of an integral row with an inline NUMBER target. source_word takes the word
# of its SOURCE row, text its value as a decimal magnitude (cap bytes) with the suffix of the row's kind -- U for the
# unsigned rows (unsigned, size_t), none for a signed one (char). The suffix comes from the receiver, not from the
# bytes: reading `row: name text` again gives the same cell. 0, or 1 when the cell is no such place or there is no room.
fn: lmx_graph_scalar_typed_text (c.LmxGraph@: g; @: cell; char@@: source_word; char@: text; size_t: cap) int
    c.LmxWalkValue@: context 0
    const: (c.LmxScalarABI@: abi 0)
    ullong: magnitude (cast: (ullong) 0)
    int: negative 0
    int: ty 0
    int: written 0
    if: g = 0 || cell = 0 || source_word = 0 || text = 0
        return: 1
    source_word[0] := 0
    context := c.lmx_value_cell_context(g\arena, cell)
    if: context = 0 || context\present = 0 || context\ref != cell || context\scalar_abi = 0
        return: 1
    abi := (cast: (const: (c.LmxScalarABI@)) context\scalar_abi)
    ty := lmx_graph_scalar_type(abi)
    if: abi\integer_magnitude = 0 || ty = c.LMX_TYPE_NONE || ty = c.LMX_TYPE_FOREIGN
        return: 1
    source_word[0] := lmx_graph_scalar_source_word((cast: (@) context\source_type))
    if: source_word[0] = 0
        return: 1
    c.lmx_walk_value_integer_parts(context, @ magnitude, @ negative)
    if: negative != 0 && magnitude != (cast: (ullong) 0)
        written := c.snprintf(text, cap, "-%llu", magnitude)
    else:
        written := c.snprintf(text, cap, "%llu", magnitude)
    ---
    if: written < 0 || (cast: (size_t) written) + 3U >= cap
        return: 1
    if: ty = c.LMX_TYPE_UNSIGNED || ty = c.LMX_TYPE_SIZE_T
        c.strcat(text, "U")
    return: 0
end: lmx_graph_scalar_typed_text

# Is the value a typed place -- a named value cell of a catalog row with an inline NUMBER target, its SOURCE exactly
# that row (a declaration `T: name literal`, lm_graph_build_typed_place)? 1 or 0.
fn: lmx_graph_typed_place (c.LmxGraph@: g; @: value) int
    char@: word 0
    char@: text 0
    int: answer 0
    if: lmx_graph_name_of(g, value) = 0
        return: 0
    text := (cast: (char@) c.calloc(64U, 1U))
    if: text != 0 && lmx_graph_scalar_typed_text(g, value, @ word, text, 64U) = 0
        answer := 1
    ---
    c.free((cast: (@) text))
    return: answer
end: lmx_graph_typed_place

# The typed place in its line form: `row: name text`. Its caller has asked lmx_graph_typed_place first.
fn: lmx_graph_dump_typed (c.LmxGraph@: g; @: value; c.FILE@: f) int
    char@: word 0
    char@: text 0
    int: status 1
    text := (cast: (char@) c.calloc(64U, 1U))
    if: text = 0
        return: 1
    if: lmx_graph_scalar_typed_text(g, value, @ word, text, 64U) = 0
        status := (cast: (int) (c.fprintf(f, "%s: %s %s", word, lmx_graph_name_of(g, value), text) < 0))
    ---
    c.free((cast: (@) text))
    return: status
end: lmx_graph_dump_typed

# The text of a value cell of a literal row (lmx_graph_number_kind)''')

    # 2. The dump: a named typed cell is a place.
    rep(r'''    if: kind = 0
        text := (cast: (char@) c.calloc(64U, 1U))
        status := 1
        if: text != 0
            status := lmx_graph_scalar_text(g, value, text, 64U)
''', r'''    if: kind = 0 && lmx_graph_typed_place(g, value) != 0
        c.fputs("(", f)
        if: lmx_graph_dump_typed(g, value, f) != 0
            return: 1
        c.fputs(")", f)
        return: 0
    ---
    if: kind = 0
        text := (cast: (char@) c.calloc(64U, 1U))
        status := 1
        if: text != 0
            status := lmx_graph_scalar_text(g, value, text, 64U)
''')
    rep(r'''        c.fprintf(f, "@: %s 0", lmx_graph_slot_name(g, args, index))
        return: 0
    if: kind != 4
        return: lmx_graph_dump_token(g, formal, f, path)
''', r'''        c.fprintf(f, "@: %s 0", lmx_graph_slot_name(g, args, index))
        return: 0
    if: kind = 0 && lmx_graph_typed_place(g, formal) != 0
        return: lmx_graph_dump_typed(g, formal, f)
    ---
    if: kind != 4
        return: lmx_graph_dump_token(g, formal, f, path)
''')
    rep(r'''        if: kind = 3 || kind = 5 || kind = 6 || kind = 8 || kind = 9 || (kind = 1 && lmx_graph_name_of(g, field) != 0)
            return: 1
''', r'''        if: kind = 3 || kind = 5 || kind = 6 || kind = 8 || kind = 9 || (kind = 1 && lmx_graph_name_of(g, field) != 0)
            return: 1
        if: kind = 0 && lmx_graph_typed_place(g, field) != 0
            return: 1
''')
    rep(r'''        if: kind = 1
            name := lmx_graph_name_of(g, value)
            if: name != 0
                c.fprintf(f, "int: %s %d\n", name, c.lmx_int_value_known(value))
''', r'''        # A typed place of a row with an inline NUMBER target (`size_t: n 0U`): the row names the type.
        if: kind = 0 && lmx_graph_typed_place(g, value) != 0
            if: lmx_graph_dump_typed(g, value, f) != 0
                return: 1
            c.fputs("\n", f)
            i := i + 1U
            continue
        ---
        if: kind = 1
            name := lmx_graph_name_of(g, value)
            if: name != 0
                c.fprintf(f, "int: %s %d\n", name, c.lmx_int_value_known(value))
''')
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("lmx_graph.lm2 patched")


if __name__ == "__main__":
    main()
