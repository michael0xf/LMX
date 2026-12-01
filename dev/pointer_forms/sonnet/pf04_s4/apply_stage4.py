"""pf04 stage 4 (design/pointer-forms/PF04-STAGE4.md): the readers of a declaration or formal Frame whose head is a written
prefix TYPE (`@char: s`, `@@char: p`, `@(2)int: p`, `@Model: p`, `@Lib\\T: p`) answer from the one consumer. P0 is not touched, so
until stage 5 no such Frame reaches them and the lowered branches keep answering: a recorded transition.
    python -I -B b4.py ROOT      ROOT holds dev/pointer_forms/sonnet/{src/l2src,tools,s5/tools}"""
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
S = ROOT / "dev/pointer_forms/sonnet"


def edit(rel, pairs):
    p = S / rel
    t = p.read_bytes().decode("utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, (rel, old[:100], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.encode("utf-8"))


edit("src/l2src/l2_frontend_helpers.lm2", [
    ("""fn: lm_compiler_decl_type_is (const: (c.LmP0Node@: source_node); const: (char@: word)) int
    return: (cast: (int) (lm_compiler_frame_head(source_node, word)))
""", """# 1 when the Frame's head is a written prefix TYPE -- more than a run of `@` (`@char`, `@@char`, `@(2)int`, `@Model`,
# `@Lib\\T`), the base in the head text, the name its only field --, and the TYPE the consumer reads from it in out. A
# lowered Frame (head a run of `@`, the base a field) and a word head answer 0: they keep their readers. pf04 stage 4.
fn: lm_compiler_decl_prefix_contract (const: (c.LmP0Node@: source_node); @@c.L2TypeContract: out) int
    @c.LmP0Text: head 0
    out[0] := 0
    if: source_node = 0 || source_node\\kind != c.LM_P0_NODE_FRAME || source_node\\as = 0 || source_node\\as\\frame = 0
        return: 0
    ---
    # The Frame is a typed head as P0 reads one: a colon Frame that is no assignment; an expression Frame stays what it was.
    if: (source_node\\as\\frame\\flags & c.LM_P0_FRAME_COLON) = 0U || (source_node\\as\\frame\\flags & c.LM_P0_FRAME_ASSIGN) != 0U
        return: 0
    ---
    head := (cast: (@c.LmP0Text) source_node\\as\\frame\\head)
    if: head = 0 || head\\length < 2U || (head\\data[0] != '@' && head\\data[0] != '[') || lm_compiler_address_depth((cast: (const: c.LmP0Text@) head)) != 0
        return: 0
    ---
    return: (cast: (int) (c.lm_compiler_type_head_read((cast: (const: c.LmP0Text@) head), out) = 1))
end: lm_compiler_decl_prefix_contract

fn: lm_compiler_decl_type_is (const: (c.LmP0Node@: source_node); const: (char@: word)) int
    @c.L2TypeContract: written 0
    if: lm_compiler_decl_prefix_contract(source_node, @ written) != 0
        # A written prefix TYPE is no word. Where the lowered head is `@` (one level of pointer) or `[]` (an Array), the
        # TYPE answers as that head did.
        if: c.strcmp(word, "@") = 0
            return: (cast: (int) (written\\kind = 2 && written\\depth = 1))
        ---
        if: c.strcmp(word, "[]") = 0
            return: (cast: (int) (written\\kind = 1))
        ---
        return: 0
    ---
    return: (cast: (int) (lm_compiler_frame_head(source_node, word)))
"""),
    ("""fn: lm_compiler_decl_depth (const: (c.LmP0Node@: source_node)) int
    if: source_node = 0 || source_node\\kind != c.LM_P0_NODE_FRAME || source_node\\as = 0 || source_node\\as\\frame = 0
        return: (cast: (int) (0))
""", """fn: lm_compiler_decl_depth (const: (c.LmP0Node@: source_node)) int
    @c.L2TypeContract: written 0
    if: source_node = 0 || source_node\\kind != c.LM_P0_NODE_FRAME || source_node\\as = 0 || source_node\\as\\frame = 0
        return: (cast: (int) (0))
    if: lm_compiler_decl_prefix_contract(source_node, @ written) != 0
        if: written\\kind = 2
            return: (cast: (int) (written\\depth))
        ---
        return: 0
    ---
"""),
    ("""fn: lm_compiler_decl_is_array (const: (c.LmP0Node@: source_node)) int
    return: (cast: (int) (lm_compiler_frame_head(source_node, "[]")))
""", """fn: lm_compiler_decl_is_array (const: (c.LmP0Node@: source_node)) int
    return: (cast: (int) (lm_compiler_decl_type_is(source_node, "[]")))
"""),
    ("""fn: lm_compiler_decl_is_reference (const: (c.LmP0Node@: source_node)) int
    return: (cast: (int) (lm_compiler_frame_head(source_node, "@")))
""", """fn: lm_compiler_decl_is_reference (const: (c.LmP0Node@: source_node)) int
    return: (cast: (int) (lm_compiler_decl_type_is(source_node, "@")))
"""),
])

edit("src/l2src/l2_frontend_resolve.lm2", [(
    """    first := c.lm_compiler_next_active((cast: (c.LmP0Field@) description\\first_field))
    n := c.lm_compiler_count_active(description)
    if: first = 0 || first\\value = 0 || n < 1
        return: (cast: (c.L2Declaration@) (0))
    depth := c.lm_compiler_address_depth((cast: (const: c.LmP0Text@) (frame\\head)))
""", """    first := c.lm_compiler_next_active((cast: (c.LmP0Field@) description\\first_field))
    n := c.lm_compiler_count_active(description)
    if: first = 0 || first\\value = 0 || n < 1
        return: (cast: (c.L2Declaration@) (0))
    # pf04 stage 4: a Frame whose head is a written prefix TYPE (`@char: s`, `@Lib\\T: p`) carries the TYPE in its head and the
    # declared name as its first field, the candidates after it; the one consumer reads the head. A lowered Frame (head a run
    # of `@`) and every other head do not take this branch.
    @c.L2TypeContract: written 0
    if: c.lm_compiler_decl_prefix_contract(source_node, @ written) != 0
        if: first\\value\\kind != c.LM_P0_NODE_ATOM || first\\value\\as = 0
            return: (cast: (c.L2Declaration@) (0))
        ---
        result := lm_compiler_dmap_get(source_node)
        if: result = 0
            result := (cast: (c.L2Declaration@) c.lm_compiler_xmalloc((cast: (size_t) (c.sizeof(c.L2Declaration)))))
            if: result = 0
                return: (cast: (c.L2Declaration@) (0))
            ---
            c.memset((cast: (@) result), 0, (cast: (size_t) (c.sizeof(c.L2Declaration))))
            result\\allocated_next := declarations_cell[0]
            declarations_cell[0] := result
            lm_compiler_dmap_put(source_node, result)
            lm_compiler_dord_put(result)
        ---
        result\\source := (cast: (c.LmP0Node@) source_node)
        result\\contract := written
        result\\name := first\\value\\as\\atom
        result\\candidate := c.lm_compiler_next_active((cast: (c.LmP0Field@) (first\\next)))
        result\\candidate_count := n - 1
        result\\asserted_contract := 0
        result\\extent := 0
        lm_compiler_cmap_index(result)
        return: (cast: (c.L2Declaration@) (result))
    ---
    depth := c.lm_compiler_address_depth((cast: (const: c.LmP0Text@) (frame\\head)))
""")])

# declaration_initial_word reads the declaration's source Frame as `[name, requirement]` (count 2) or `[inner Frame]`; a written
# prefix TYPE keeps its base in the head, so for a one-level reference the base word is the contract's leaf word.
edit("src/l2src/l2_frontend_types.lm2", [(
    """    outer := c.lm_compiler_application(declaration\\source)
    if: outer = 0
        return: (cast: (c.LmP0Text@) (0))
""", """    outer := c.lm_compiler_application(declaration\\source)
    if: outer = 0
        return: (cast: (c.LmP0Text@) (0))
    # pf04 stage 4: a written prefix TYPE (`@Model: p`) holds its base in the head; the initial referent of a one-level
    # reference to the word the contract names is that word, as `@: p Model` gave.
    @c.L2TypeContract: written 0
    if: c.lm_compiler_decl_prefix_contract(declaration\\source, @ written) != 0
        word := c.lm_compiler_contract_leaf(declaration\\contract, @ depth, @ qualified)
        if: depth = 1 && word != 0 && written\\kind = 2
            return: (cast: (c.LmP0Text@) (word))
        ---
        return: (cast: (c.LmP0Text@) (0))
    ---
""")])

for rel in ("tools/build.lm2", "s5/tools/build.lm2"):
    edit(rel, [
        ("    char@@: frontend_names c.calloc(288U, sizeof(char@))" + chr(10), "    char@@: frontend_names c.calloc(289U, sizeof(char@))" + chr(10)),
        ('    frontend_names[287] := "lm_compiler_active_field_after"' + chr(10),
         '    frontend_names[287] := "lm_compiler_active_field_after"' + chr(10) + '    frontend_names[288] := "lm_compiler_decl_prefix_contract"' + chr(10)),
        ('"l2_frontend_helpers", frontend_names, 288, 1)', '"l2_frontend_helpers", frontend_names, 289, 1)'),
    ])
print("ok")
