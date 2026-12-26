#!/usr/bin/env python3
# `p :@ @method` declares a pointer to the known method Structure without calling it (LMX_semantics :2001); «obtaining or storing its address never changes its parent» (:1003).
# Here: the BARE name after `@` of a method or a named block with code is its address, as the path `@(Module\method)` already is.
#   python3 -B apply.py TREE   (over kernel 222 with the parts of 223; stops if a block is not there)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "state_node_out_to_int:" not in t, "applied already"


def once(old, new):
    global t
    assert t.count(old) == 1, (old[:100], t.count(old))
    t = t.replace(old, new)


# the checks that a reference to a method passes, taken out of the path so that a bare name passes the same ones
head = "                    named_method :@KernelLmx out\\container\n                    if: state\\flat != 0 && Walk\\state_slot_to_int\\callable(state (cast: (@@) @named_method)) != 0\n"
tail = "                            out\\container := 0\n                            current := 0\n"
a = t.index(head)
assert t.count(head) == 1
b = t.index(tail, a) + len(tail)
block = t[a + len(head):b]
assert "out\\method_ref := named_method" in block
body = []
for line in block.split("\n"):
    if line.strip() == "current := 0":
        continue
    assert not line or line.startswith(" " * 24), line
    body.append(line[8:] if line else line)
body = "\n".join(body).rstrip("\n")
t = t[:a + len(head)] + '''                        referred :int Walk\\state_node_out_to_int\\reference(state named_method out)
                        if: referred = 2
                            return: 2
                        if: referred != 0
                            outcome := referred
                        else: if: out\\method_ref != 0
                            current := 0
''' + t[b:]

once('''        state_slot_to_ref_lmx_addressed:
''', '''        # a name or a path that names a method and does not call it is a reference to it, written as the address of its C function (the TYPE of the reference is no TYPE of the walk's); a method whose
        # owners above hold places it needs has hidden formals, which a TYPE of its own does not know: its address is that of its entry. 0: out holds the reference, or a note was made
        state_node_out_to_int:
            state :@WalkState
            named_method :@KernelLmx
            out :@WalkType
            return: int
            reference:
                arena :@KernelArena state\\arena
                outcome :int 0
                out\\method_ref := 0
''' + body + '''
                return: outcome
        ---
        state_slot_to_ref_lmx_addressed:
''')

once('''            # the Structure `@Name` names, 0 for another form
''', '''            # the method that one bare name names, a sibling or one above: a Structure with code of its own, where the name is no place; 0 otherwise
            method:
                arena :@KernelArena state\\arena
                if: state\\flat = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\atom
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: word = 0 || Printer\\arena_name\\composite(arena word) != 0 || Walk\\state_text_to_char\\shared_type(state word) != 0
                    return: 0
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                kept_named :int state\\named
                state\\wanted := word
                state\\found := 0
                found :@KernelLmx 0
                if: Walk\\state_to_int\\find(state) = 0
                    state\\named := 0
                    found := Walk\\state_name_to_ref_lmx\\structure(state word)
                    method_of :int 0
                    if: state\\named = 1 && found != 0 && found\\parent != 0
                        above :@@ (cast: (@@) found\\parent\\storage)
                        at :size_t 0U
                        while: at < length(found\\parent)
                            # a method is a Structure whose members are statements (UnitDeclarations is_method); a TYPE block and data are none
                            if: (cast: (@KernelLmx) above[at]) = found && UnitDeclarations\\arena_slot_to_int\\is_method(arena above + at) != 0
                                method_of := 1
                            at := at + 1U
                    if: method_of = 0
                        found := 0
                state\\wanted := kept_wanted
                state\\found := kept_found
                state\\named := kept_named
                return: found
            # the Structure `@Name` names, 0 for another form
''')

# the TYPE walk of `@name`
once('''                        out\\type := Types\\arena_item\\pointer(arena Walk\\state_owner_to_ref_lmx\\described(state model))
                        out\\open := 0
                        return: 0
''', '''                        out\\type := Types\\arena_item\\pointer(arena Walk\\state_owner_to_ref_lmx\\described(state model))
                        out\\open := 0
                        return: 0
                    referred_method :@KernelLmx Walk\\state_slot_to_ref_lmx_addressed\\method(state (cast: (@@) holder\\storage))
                    if: referred_method != 0
                        out\\sort := Operations\\sorts\\value
                        out\\type := 0
                        out\\open := 0
                        return: Walk\\state_node_out_to_int\\reference(state referred_method out)
''')

# the writer of `@name`
once('''                        state\\bind_callee := kept_callee_of
                        state\\want_name := kept_name
                        return: node_written
                if: Walk\\state_slot_to_int\\lexical(state slot) != 0
''', '''                        state\\bind_callee := kept_callee_of
                        state\\want_name := kept_name
                        return: node_written
                    referred_method :@KernelLmx Walk\\state_slot_to_ref_lmx_addressed\\method(state (cast: (@@) holder\\storage))
                    if: referred_method != 0
                        graph_cell :@WalkType Walk\\state_to_ref_type\\cell(state)
                        if: graph_cell = 0
                            return: Walk\\state_form_to_int\\note(state "depth" "A depth or index path that names no place of the graph is not written yet.")
                        graph_outcome :int Walk\\state_slot_out_to_int\\type(state slot graph_cell)
                        state\\top := state\\top - 1U
                        if: graph_outcome != 0
                            return: graph_outcome
                        if: graph_cell\\method_hidden != 0 && Walk\\state_slot_to_int_handed\\on(state slot) = 0
                            return: Walk\\state_form_to_int\\note(state "the address of a method that needs a place of an owner above is kept, called or given to C, and not handed to a call of a method:" 0)
                        state\\callee := referred_method
                        address_written :int Walk\\state_text_to_int\\method_address(state text)
                        state\\callee := 0
                        return: address_written
                if: Walk\\state_slot_to_int\\lexical(state slot) != 0
''')
# a LOCAL of the method with a bare `@` and a written method, `p :@ @remember`, is called by its bare name as a field or an input of front-observer is (over texts/front-observer): the declared
# method gives the call; after `p := @other` the place goes the way of every field call
once('''            # the Structure `@Name` names, 0 for another form
''', '''            # the method that a local declaration with a bare `@` writes, `p :@ @m`, `p :@ @(A\\m)`; 0 for any other declaration
            written_method:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\declaration
                    return: 0
                declaration :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(declaration) < 3U
                    return: 0
                typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state slot 1U)
                if: typed = 0 || length(typed) != 1U || ((cast: (@char) typed\\storage))[0] != '@'
                    return: 0
                return: Walk\\state_slot_to_ref_lmx_addressed\\value_method(state (cast: (@@) declaration\\storage) + 2U)
            # the method that a written value `@m`, `@(A\\m)` names; 0 otherwise
            value_method:
                arena :@KernelArena state\\arena
                found :@KernelLmx Walk\\state_slot_to_ref_lmx_addressed\\consumer(state slot)
                if: found != 0
                    if: Walk\\state_slot_to_int\\callable(state (cast: (@@) @found)) = 0
                        return: 0
                    return: found
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                sign :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                if: sign = 0 || length(over) != 1U || Printer\\arena_name_word\\equals(arena sign "@") = 0
                    return: 0
                return: Walk\\state_slot_to_ref_lmx_addressed\\method(state (cast: (@@) over\\storage))
            # the Structure `@Name` names, 0 for another form
''')

once('''                        owner@ := level
                if: method = 0
                    cell@ := 0
                state\\called_shape := 0
''', '''                        owner@ := level
                if: method = 0 && seen = 1 && nearest\\cell != 0 && nearest\\owner != 0 && state\\method != 0
                    inside :@KernelLmx nearest\\owner
                    while: inside != 0 && inside != state\\method
                        inside := inside\\parent
                    if: inside != 0
                        method := Walk\\state_slot_to_ref_lmx_addressed\\written_method(state nearest\\cell)
                        if: method != 0
                            cell@ := nearest\\cell
                            # the place is a local of the group: it is written by its name
                            owner@ := state\\group
                if: method = 0
                    cell@ := 0
                state\\called_shape := 0
''')
# `p := @other` at a place of `p :@ @m` keeps to the signature of m (LMX_semantics :2001, «when the types are compatible»): the store is refused, not the call
once('''        state_slot_to_ref_lmx_addressed:
''', '''        # 1 refused: the store of a method of another signature into a place declared `:@ @m`; 0 for every other assignment
        state_slot_to_int_method:
            state :@WalkState
            operands :@@
            return: int
            stored:
                arena :@KernelArena state\\arena
                if: state\\method = 0 || Printer\\arena_place\\field(arena operands) != Printer\\field\\atom
                    return: 0
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                kept_named :int state\\named
                met :c.NameHit sys.c\\zero(c.NameHit)
                state\\wanted := Names\\arena_slot\\lookup(arena operands)
                state\\found := 0
                seen :int Walk\\state_into_to_int\\find(state @met)
                declared :@KernelLmx 0
                if: seen = 1 && met\\cell != 0
                    declared := Walk\\state_slot_to_ref_lmx_addressed\\written_method(state met\\cell)
                other :@KernelLmx 0
                if: declared != 0
                    other := Walk\\state_slot_to_ref_lmx_addressed\\value_method(state operands + 1U)
                state\\wanted := kept_wanted
                state\\found := kept_found
                state\\named := kept_named
                if: other = 0 || other = declared
                    return: 0
                ours :@LowerText LowerOut\\to_ref_text\\new()
                theirs :@LowerText LowerOut\\to_ref_text\\new()
                if: ours = 0 || theirs = 0
                    return: 2
                Walk\\state_holder_text_to_int\\signature(state Walk\\method_group_to_ref_lmx\\of(state declared) ours 0U)
                Walk\\state_holder_text_to_int\\signature(state Walk\\method_group_to_ref_lmx\\of(state other) theirs 0U)
                differ :int (cast: (int) (ours\\used != theirs\\used || (ours\\used != 0U && Memory\\left_right_count\\compare((cast: (@char) ours\\bytes) (cast: (@char) theirs\\bytes) ours\\used) != 0)))
                LowerOut\\text_to_int\\release(ours)
                LowerOut\\text_to_int\\release(theirs)
                if: differ = 0
                    return: 0
                state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) other))
                return: Walk\\state_rule_to_int\\refuse(state "the method is of another signature than the one this place was declared with (LMX_semantics :2001)")
        ---
        state_slot_to_ref_lmx_addressed:
''')

once('''                assigning :int Walk\\lmx_text_to_int\\among(name ":=")
''', '''                assigning :int Walk\\lmx_text_to_int\\among(name ":=")
                if: assigning != 0 && state\\flat != 0
                    refused_store :int Walk\\state_slot_to_int_method\\stored(state operands)
                    if: refused_store != 0
                        return: refused_store
''')

once('''                if: Walk\\lmx_text_to_int\\among(word ":=") != 0 && length(body) = 2U
                    if: state\\flat != 0 && Walk\\state_slot_text_to_int\\empty_target(state inner text) != 0
''', '''                if: Walk\\lmx_text_to_int\\among(word ":=") != 0 && length(body) = 2U && state\\flat != 0
                    refused_store_of :int Walk\\state_slot_to_int_method\\stored(state inner)
                    if: refused_store_of != 0
                        return: refused_store_of
                if: Walk\\lmx_text_to_int\\among(word ":=") != 0 && length(body) = 2U
                    if: state\\flat != 0 && Walk\\state_slot_text_to_int\\empty_target(state inner text) != 0
''')
p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    rows = table.read_bytes()
    for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
        if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
            rows += row
    table.write_bytes(rows)
print("applied: the bare name of a method after `@` is its address")
