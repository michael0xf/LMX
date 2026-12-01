"""K2, S1: the one pass over the inputs of a data -- applied to the repository tree by exact replacements.

    python k2s1_apply.py REPO_SELFBUILD [--check]

Each replacement must find its text exactly once; with --check nothing is written, only the counts are printed.
Raw strings: the LMX sources hold backslashes (`input\\holder`) and build.lm2 holds the kernel header as a C string
with literal backslash-n.
"""
import io
import sys

RUN_OLD_1 = r"""fn: lmx_graph_input_field (c.LmxGraph@: g; c.Lmx@: data; size_t: index) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@: name 0
    int: place 0
    name := lmx_graph_binding_name(g, data, c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, data, index)), 1, @ place)
    if: name = 0 || state = 0 || name = state\w_return
        return: 0
    return: place
"""

RUN_NEW_1 = r"""fn: lmx_graph_input_field (c.LmxGraph@: g; c.Lmx@: data; size_t: index) int
    return: lmx_graph_input_place(g, data, c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, data, index)))
end: lmx_graph_input_field

# Is the place raw an input of a structural call: it declares a place (lmx_graph_binding_name gives its name and sets
# place) whose name is not `return` (the book #fn-signature: `return` describes a result and is no input). Structures,
# callables and executable records are no input. raw is a field of data read through lmx_graph_binding_leaf, or a
# declaration given to the modifiers of a field. 1 or 0.
fn: lmx_graph_input_place (c.LmxGraph@: g; c.Lmx@: data; @: raw) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@: name 0
    int: place 0
    if: state = 0
        return: 0
    name := lmx_graph_binding_name(g, data, raw, 1, @ place)
    if: name = 0 || name = state\w_return
        return: 0
    return: place
end: lmx_graph_input_place

# The one pass over the inputs of a data block (step 21.7 K2): each call answers the next input and moves the cursor; 0
# ends the pass. The fields are taken in written order. A field whose modifiers take declarations (lmx_graph_marked_count)
# gives each of them as an input of its own (lmx_graph_declared_at): its position is the arguments of the modifiers and
# its index there; any other field is one place, an input when it declares one (lmx_graph_input_place). Three numbers are
# kept apart in input: the ordinal among the inputs, the physical slot of the data it stands in, and the position of its
# declaration. formal is the number the formals of the data give the same input (lmx_graph_formal_width), apart from the
# ordinal: the Values of a legacy launch are indexed by it. The cursor starts zeroed. 1 and the next input in input; 0 at
# the end; 2 for a field whose declarations cannot be read.
fn: lmx_graph_input_next (c.LmxGraph@: g; c.Lmx@: data; c.LmxGraphInputCursor@: cursor; c.LmxGraphInput@: input) int
    @: raw void 0
    size_t: marked 0U
    size_t: count c.lmx_graph_count(data)
    int: place 0
    if: cursor = 0 || input = 0
        return: 2
    while: cursor\field < count
        marked := lmx_graph_marked_count(g, data, cursor\field)
        if: marked != 0U
            if: c.lmx_graph_declared_at(g, data, cursor\field, cursor\declared, @ input\holder, @ input\at) != 0
                return: 2
            ---
            input\declared := c.lmx_graph_get_in(g, input\holder, input\at)
            input\slot := cursor\field
            input\ordinal := cursor\ordinal
            input\formal := cursor\formal
            input\name := lmx_graph_binding_name(g, data, input\declared, 1, @ place)
            cursor\ordinal := cursor\ordinal + 1U
            cursor\formal := cursor\formal + 1U
            cursor\declared := cursor\declared + 1U
            if: cursor\declared = marked
                cursor\declared := 0U
                cursor\field := cursor\field + 1U
            ---
            return: 1
        ---
        raw := c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, data, cursor\field))
        input\formal := cursor\formal
        cursor\formal := cursor\formal + 1U
        input\slot := cursor\field
        cursor\field := cursor\field + 1U
        if: lmx_graph_input_place(g, data, raw) != 0
            input\holder := data
            input\at := input\slot
            input\declared := raw
            input\name := lmx_graph_binding_name(g, data, raw, 1, @ place)
            input\ordinal := cursor\ordinal
            cursor\ordinal := cursor\ordinal + 1U
            return: 1
        ---
    ---
    return: 0
end: lmx_graph_input_next
"""

RUN_OLD_2A = r"""    size_t: i 0U
    size_t: marked 0U
    size_t: ordinal 0U
    int: status 0
    int: view 0
    if: frame = 0 || active = 0 || active\code != code || body = 0
        return: 5
"""

RUN_NEW_2A = r"""    size_t: i 0U
    size_t: marked 0U
    size_t: ordinal 0U
    c.LmxGraphInputCursor: cursor
    c.LmxGraphInput: input
    int: next 1
    int: status 0
    int: view 0
    if: frame = 0 || active = 0 || active\code != code || body = 0
        return: 5
"""

RUN_OLD_2B = r"""    view := (cast: (int) (body = code && data != code))
    while: i < c.lmx_graph_count(data) && status = 0
        marked := lmx_graph_marked_count(g, data, i)
        if: marked != 0U
            status := lmx_graph_work_open_marked(g, frame, data, body, i, marked, ordinal)
            ordinal := ordinal + marked
        if: marked = 0U && (view = 0 || lmx_graph_input_field(g, data, i) != 0)
            status := lmx_graph_work_open_row(g, frame, data, body, i, c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, data, i)), 1, ordinal)
            ordinal := ordinal + 1U
        i := i + 1U
    ---
"""

RUN_NEW_2B = r"""    view := (cast: (int) (body = code && data != code))
    if: view != 0
        # A structural launch opens its rows by the one pass over the inputs (lmx_graph_input_next): a field that is no
        # input takes no number. The Values a legacy launch supplies are indexed by the number the formals of the data
        # give the input (lmx_graph_launch_value, lmx_graph_invoke_data_value). The two numbers differ when a Structure,
        # `return` or a callable stands before an input, so the supplied Value is read by the formal number.
        cursor\field := 0U
        cursor\declared := 0U
        cursor\ordinal := 0U
        cursor\formal := 0U
        while: status = 0 && next = 1
            next := lmx_graph_input_next(g, data, @ cursor, @ input)
            if: next = 1
                status := lmx_graph_work_open_row(g, frame, data, body, input\slot, input\declared, 1, input\formal)
            ---
            if: next = 2
                status := 2
            ---
        ---
    else:
        while: i < c.lmx_graph_count(data) && status = 0
            marked := lmx_graph_marked_count(g, data, i)
            if: marked != 0U
                status := lmx_graph_work_open_marked(g, frame, data, body, i, marked, ordinal)
                ordinal := ordinal + marked
            if: marked = 0U
                status := lmx_graph_work_open_row(g, frame, data, body, i, c.lmx_graph_binding_leaf(g, c.lmx_graph_get_in(g, data, i)), 1, ordinal)
                ordinal := ordinal + 1U
            i := i + 1U
        ---
    ---
"""

RUN_OLD_3 = r"""    count := c.lmx_graph_count(args)
    width := c.lmx_graph_count(data)
"""

RUN_NEW_3 = r"""    count := c.lmx_graph_count(args)
    # The width the binder gives the formals of the data (lmx_graph_bind_fields_mode): from is indexed by it, and the
    # search for the slot of an actual runs to it -- a declaration given to the modifiers of a field has a number of its
    # own, beyond the count of the fields.
    width := lmx_graph_formal_width(g, data)
"""

RUN = [
    ("src/l2src/lmx_graph_run.lm2", RUN_OLD_1, RUN_NEW_1),
    ("src/l2src/lmx_graph_run.lm2", RUN_OLD_2A, RUN_NEW_2A),
    ("src/l2src/lmx_graph_run.lm2", RUN_OLD_2B, RUN_NEW_2B),
    ("src/l2src/lmx_graph_run.lm2", RUN_OLD_3, RUN_NEW_3),
]

BUILD_OLD = r"""    int: binding_open\nend: LmxGraphFrame\n\n# Temporary compiler stack storage"""

BUILD_NEW = (r"""    int: binding_open\nend: LmxGraphFrame\n\n"""
             r"""struct: LmxGraphInputCursor\n"""
             r"""    # The place of the one pass over the inputs of a data (lmx_graph_input_next): the field, the declaration given\n"""
             r"""    # to the modifiers of a field, the number of the input among the inputs, and the number the formals of the data\n"""
             r"""    # give it. Zeroed starts the pass.\n"""
             r"""    size_t: field\n"""
             r"""    size_t: declared\n"""
             r"""    size_t: ordinal\n"""
             r"""    size_t: formal\n"""
             r"""end: LmxGraphInputCursor\n\n"""
             r"""struct: LmxGraphInput\n"""
             r"""    # One input of a data by the one pass (lmx_graph_input_next), three numbers apart: the ordinal among the inputs,\n"""
             r"""    # the physical slot of the data it stands in, and the position of its declaration -- holder and at: the data\n"""
             r"""    # itself for a plain field, the arguments of a field's modifiers for a declaration given to them. formal is the\n"""
             r"""    # number the formals of the data give the same input, apart from the ordinal.\n"""
             r"""    size_t: ordinal\n"""
             r"""    size_t: slot\n"""
             r"""    @: Lmx holder\n"""
             r"""    size_t: at\n"""
             r"""    @: void declared\n"""
             r"""    @: char name\n"""
             r"""    size_t: formal\n"""
             r"""end: LmxGraphInput\n\n"""
             r"""# Temporary compiler stack storage""")

BUILD = [("tools/build.lm2", BUILD_OLD, BUILD_NEW)]


def main():
    tree = sys.argv[1]
    check = "--check" in sys.argv
    ok = True
    texts = {}
    for path, old, new in RUN + BUILD:
        full = tree + "/" + path
        if full not in texts:
            texts[full] = io.open(full, encoding="utf-8", newline="").read()
        found = texts[full].count(old)
        print("%s: found %d" % (path, found))
        if found != 1:
            ok = False
            continue
        texts[full] = texts[full].replace(old, new)
    if not ok or check:
        print("nothing written" if not check else "check only")
        return
    for full, text in texts.items():
        io.open(full, "w", encoding="utf-8", newline="").write(text)
        print("written " + full)


if __name__ == "__main__":
    main()
