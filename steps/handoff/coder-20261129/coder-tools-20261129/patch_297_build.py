"""297: the typed place in the builder (l2_graph_build.lm2) and a memory note.

    python patch_297_build.py <package-root>
"""
import io
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1]) / "out/selfbuild/src/l2src/l2_graph_build.lm2"
    text = io.open(path, "r", encoding="utf-8", newline="").read()

    def rep(old, new):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (text.count(old), old[:80]))
        text = text.replace(old, new)

    rep(r'''fn: lm_graph_build_node (c.LmxGraph@: g; c.Lmx@: parent; c.LmP0Node@: nd; int: described; @@: out) int
''', r'''# A primitive declaration with a ready integral literal of a row that has an inline NUMBER target -- `size_t: n 0U`,
# `unsigned: a 3U`, `char: c 65` --: the value cell of that row, named at its cell as an int place is (lm_graph_build_place).
# The written literal is received by the declared row before any C99 type is chosen (lmx_graph_number_in). int and the
# reference declarations keep lm_graph_build_place; a row without a NUMBER target, a floating spelling, a name or an
# expression keep their written Frame. 0 and the cell in out (0 for another form); 2 for a literal out of the range of
# its row: construction refuses it and does not keep it as a declaration; 1 without memory.
fn: lm_graph_build_typed_place (c.LmxGraph@: g; c.LmP0Frame@: fr; char@: head; @@: out) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.LmP0Field@: f1 0
    c.LmP0Field@: f2 0
    c.LmP0Text@: name 0
    c.LmP0Text@: literal 0
    int: v 0
    int: status 0
    if: out = 0
        return: 2
    out[0] := 0
    if: state = 0 || fr = 0 || head = state\w_int || head = state\w_at || c.lmx_graph_primitive_receiver(head) = 0
        return: 0
    if: lm_graph_count_active(lm_graph_p0_body(fr)) != 2U
        return: 0
    f1 := lm_graph_next_active(lm_graph_p0_first(lm_graph_p0_body(fr)))
    f2 := lm_graph_next_active(lm_graph_p0_next(f1))
    if: f1 = 0 || f2 = 0 || f1\value\kind != c.LM_P0_NODE_ATOM || f2\value\kind != c.LM_P0_NODE_ATOM
        return: 0
    name := lm_graph_p0_atom(lm_graph_p0_value(f1))
    if: lm_graph_int_literal(name, @ v) != 0
        return: 0
    literal := lm_graph_p0_atom(lm_graph_p0_value(f2))
    status := c.lmx_graph_number_in(g, lm_graph_p0_data(literal), lm_graph_p0_length(literal), head, @ out[0])
    if: status = 1
        return: 2
    if: status = 2
        return: 0
    if: status != 0 || out[0] = 0
        return: 1
    if: c.lmx_graph_name_address(g, out[0], lm_graph_p0_name_word(name)) != 0
        return: 1
    return: 0
end: lm_graph_build_typed_place

fn: lm_graph_build_node (c.LmxGraph@: g; c.Lmx@: parent; c.LmP0Node@: nd; int: described; @@: out) int
''')
    rep(r'''        if: described = 0 && lm_graph_until_tail((cast: (c.LmP0Trailer@) frame\trailer)) = 0
            value := lm_graph_build_place(g, frame)
''', r'''        if: described = 0 && lm_graph_until_tail((cast: (c.LmP0Trailer@) frame\trailer)) = 0
            status := lm_graph_build_typed_place(g, frame, head, @ value)
            if: status != 0
                return: status
            if: value != 0
                out[0] := value
                return: 0
            ---
            value := lm_graph_build_place(g, frame)
''')
    rep(r'''    if: kind = 1 || kind = 5 || kind = 6 || kind = 8 || kind = 9
        return: (cast: (int) (c.lmx_graph_slot_name(g, result, index) != 0))
''', r'''    if: kind = 1 || kind = 5 || kind = 6 || kind = 8 || kind = 9
        return: (cast: (int) (c.lmx_graph_slot_name(g, result, index) != 0))
    if: kind = 0
        return: (cast: (int) (c.lmx_graph_name_of(g, leaf) != 0))
''')
    rep(r'''# A statically described primitive place, named at its cell (§3.2): int with
# no value or a literal, and the required int-reference without a candidate.
# Other models and computed initializers keep their ordinary receiver Frame.
''', r'''# A statically described primitive place, named at its cell (§3.2): int with
# no value or a literal, and the required int-reference without a candidate.
# Other models and computed initializers keep their ordinary receiver Frame;
# a declaration of another row with a ready integral literal is lm_graph_build_typed_place.
''')
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("l2_graph_build.lm2 patched")


if __name__ == "__main__":
    main()
