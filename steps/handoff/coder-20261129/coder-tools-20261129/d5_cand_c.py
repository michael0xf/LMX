"""Candidate C of the d5 fix as an overlay file, outside the repository tree: a copy of the repository's
lmx_graph_run.lm2 with two blocks replaced -- the candidate list of a call (lmx_graph_call_candidates) and the
registry part of the binding search (lmx_graph_select_binding) -- and one pure query added.

    python d5_cand_c.py REPO_RUN_LM2 OUT_RUN_LM2
"""
import sys

OLD_CANDIDATES = """    out[0] := 0
    count[0] := 0U
    while: level != 0 && n = 0U
        n := c.lmx_graph_space_count(g, level, name)
        # A callable holds its blocks: the names its code and its data declare are rows of those blocks.
        if: n = 0U && c.lmx_graph_method(g, level) != 0
            found := c.lmx_graph_method_code(g, level)
            n := c.lmx_graph_space_count(g, found, name)
            if: n = 0U
                found := c.lmx_graph_method_data(g, level)
                n := c.lmx_graph_space_count(g, found, name)
            if: n != 0U
                level := found
            ---
        if: n = 0U
            level := (cast: (c.Lmx@) level\\parent)
        ---
"""

NEW_CANDIDATES = """    int: pending 0
    out[0] := 0
    count[0] := 0U
    while: level != 0 && n = 0U && pending = 0
        n := c.lmx_graph_space_count(g, level, name)
        # A callable holds its blocks: the names its code and its data declare are rows of those blocks.
        if: n = 0U && c.lmx_graph_method(g, level) != 0
            found := c.lmx_graph_method_code(g, level)
            n := c.lmx_graph_space_count(g, found, name)
            if: n = 0U
                found := c.lmx_graph_method_data(g, level)
                n := c.lmx_graph_space_count(g, found, name)
            ---
            # A declaration of this written name in the data that is not applied yet makes the callable the nearest level that
            # declares the name: the levels around it are shadowed. The query applies nothing; the call reads its head as
            # today (lmx_graph_application_head), and that read reaches the declaration (lmx_graph_select_binding).
            if: n = 0U
                pending := lmx_graph_fn_pending(g, found, name)
            ---
            if: n != 0U
                level := found
            ---
        if: n = 0U && pending = 0
            level := (cast: (c.Lmx@) level\\parent)
        ---
"""

OLD_HEAD = """# The declarations a call of name can select (the book #declaration-selection, «how a declaration is selected», 1):
"""

NEW_HEAD = """# Is a declaration of fn or sub of the written name among the fields of block, not applied yet -- a receiver given an
# argument the traversal computes (lmx_graph_fn_apply)? The written name is read without evaluation (lmx_graph_fn_decl_name);
# the construction is asked by the source record (lmx_graph_binding_method). The query applies nothing. 1 or 0.
fn: lmx_graph_fn_pending (c.LmxGraph@: g; c.Lmx@: block; char@: name) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    @: raw void 0
    char@: head 0
    size_t: i 0U
    if: state = 0 || block = 0 || name = 0
        return: 0
    while: i < c.lmx_graph_count(block)
        raw := c.lmx_graph_get_in(g, block, i)
        head := c.lmx_graph_name_of(g, raw)
        # The written name first: the query of the construction walks the rows of the space, and is asked for this name only.
        if: c.lmx_graph_kind(g, raw) = 4 && (head = state\\w_fn || head = state\\w_sub) && lmx_graph_fn_decl_name(g, (cast: (c.Lmx@) raw)) = name && lmx_graph_binding_method(g, block, raw) = 0
            return: 1
        i := i + 1U
    ---
    return: 0
end: lmx_graph_fn_pending

# The declarations a call of name can select (the book #declaration-selection, «how a declaration is selected», 1):
"""

OLD_SELECT = """                status[0] := lmx_graph_binding_read(g, (cast: (c.Lmx@) active_frame\\data), at, prepare, @ value)
                if: status[0] != 0
                    return: 0
                if: lmx_graph_binding_unlowered(g, value, prepare, status) != 0
                    return: 0
"""

NEW_SELECT = """                status[0] := lmx_graph_binding_read(g, (cast: (c.Lmx@) active_frame\\data), at, prepare, @ value)
                if: status[0] != 0
                    return: 0
                # A required name nothing bound yet, which the own data of this launch declares by a receiver not applied yet -- a
                # declaration of fn or sub of this written name whose argument the traversal computes: only a read reaches it
                # (#declaration-visibility). It is applied now, by the one apply, at the selected record, and the name answers; a
                # refusal of the apply is the answer of the read.
                if: value = 0 && prepare != 0 && dynamic = 0 && active_frame\\data = c.lmx_graph_method_data(g, active_frame\\code)
                    raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) active_frame\\data), at)
                    head := c.lmx_graph_name_of(g, raw)
                    if: c.lmx_graph_kind(g, raw) = 4 && (head = state\\w_fn || head = state\\w_sub) && lmx_graph_fn_decl_name(g, (cast: (c.Lmx@) raw)) = name
                        status[0] := lmx_graph_fn_apply(g, (cast: (c.Lmx@) active_frame\\data), at)
                        if: status[0] != 0
                            return: 0
                        value := (cast: (@) lmx_graph_binding_method(g, (cast: (c.Lmx@) active_frame\\data), raw))
                    ---
                ---
                if: lmx_graph_binding_unlowered(g, value, prepare, status) != 0
                    return: 0
"""

OLD_LOCALS = """    c.LmxGraphWork@: row 0
    @: value void 0
    c.LmxWalkValue@: input 0
    char@: head 0
    size_t: slot 0U
    size_t: at 0U
    size_t: found 0U
    int: dynamic 0
    int: receiver 0
    selected[0] := 0
    held[0] := 0
    declared[0] := 0
    status[0] := 0
    if: g = 0 || name = 0
        return: 0
    # The reserved word node names the space above the live launch's code (lmx_graph_node_space), never a binding: it is
"""

NEW_LOCALS = """    c.LmxGraphWork@: row 0
    @: value void 0
    @: raw void 0
    c.LmxWalkValue@: input 0
    char@: head 0
    size_t: slot 0U
    size_t: at 0U
    size_t: found 0U
    int: dynamic 0
    int: receiver 0
    selected[0] := 0
    held[0] := 0
    declared[0] := 0
    status[0] := 0
    if: g = 0 || name = 0
        return: 0
    # The reserved word node names the space above the live launch's code (lmx_graph_node_space), never a binding: it is
"""


def main():
    text = open(sys.argv[1], encoding="utf-8", newline="").read()
    for old, new in ((OLD_CANDIDATES, NEW_CANDIDATES), (OLD_HEAD, NEW_HEAD), (OLD_SELECT, NEW_SELECT), (OLD_LOCALS, NEW_LOCALS)):
        if text.count(old) != 1:
            raise SystemExit("a block is found %d times: %r" % (text.count(old), old[:60]))
        text = text.replace(old, new)
    open(sys.argv[2], "w", encoding="utf-8", newline="").write(text)
    print("candidate C written: %d bytes" % len(text.encode("utf-8")))


if __name__ == "__main__":
    main()
