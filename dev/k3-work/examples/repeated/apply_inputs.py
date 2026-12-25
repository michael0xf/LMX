#!/usr/bin/env python3
# repeated, inputs (examples, 25 December 2026; item 28 part 3), over apply.py. A group that declares one name twice has the parameters `name`, `lm_1_name`;
# the method reads and writes them as `(i)name`; a call gives them by position or as `(i)name := v`; a bare `name := v` is refused as ambiguous, and so
# is leaving one of them to its default (not written yet). Arrays among them are not written. Usage: apply.py KERNELFOLDER, then apply_inputs.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
name = "walk.lm2"
text = open(folder / name, newline="").read()
crlf = "\r\n" in text


def lay(old, new):
    global text
    if crlf:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)


# the parts of `(i)name`, in one place
start = text.index("                composite :@KernelLmx Names\\arena_slot\\lookup(arena slot)", text.index("        state_slot_into_to_int:"))
end = text.index("                state\\wanted := name", start)
text = text[:start] + """                number :size_t 0U
                name :@KernelLmx 0
                if: Walk\\state_slot_number_to_int\\parsed(state slot @number @name) = 0
                    return: 0
""".replace("\n", "\r\n" if crlf else "\n") + text[end:]
lay("""                into\\asked := number + 1
""", """                into\\asked := (cast: (int) (number)) + 1
""")
lay("""    state_name_size_to_size_t:
""" if False else """        state_name_size_to_size_t:
""", """        state_slot_number_to_int:
            state :@WalkState
            slot :@@
            number :@size_t
            said :@@KernelLmx
            return: int
            # the number and the name of the word `(i)name` in the composite cell at slot (1); 0 where the cell holds no such word
            parsed:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\composite
                    return: 0
                composite :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: composite = 0 || length(composite) != 2U
                    return: 0
                parts :@@ (cast: (@@) composite\\storage)
                numbered :@KernelLmx (cast: (@KernelLmx) parts@)
                if: Printer\\arena_place\\field(arena parts + 1U) != Printer\\field\\atom || length(numbered) != 1U
                    return: 0
                digits :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) numbered\\storage))
                name :@KernelLmx Names\\arena_slot\\lookup(arena parts + 1U)
                if: digits = 0 || name = 0 || Printer\\arena_name\\composite(arena digits) != 0 || Printer\\arena_name\\composite(arena name) != 0 || length(digits) = 0U
                    return: 0
                value :size_t 0U
                at :size_t 0U
                while: at < length(digits)
                    digit :char ((cast: (@char) digits\\storage))[at]
                    if: digit < '0' || digit > '9' || value > 1000U
                        return: 0
                    value := value * 10U + (cast: (size_t) (digit - '0'))
                    at := at + 1U
                number[0] := value
                said[0] := name
                return: 1
        ---
        state_name_size_to_size_t:
""")

# a place of the DATA of the method's own group is its parameter
lay("""                if: seen != 1 || into\\place != 1
                    return: 2
                return: 1
""", """                if: seen != 1
                    return: 2
                if: into\\place = 2 && into\\owner = state\\group
                    return: 4
                if: into\\place != 1
                    return: 2
                return: 1
""")
old = """                if: asked != 1
                    return: Walk\\state_form_to_int\\note(state "an occurrence of a name that is no local")
"""
new = """                if: asked != 1 && asked != 4
                    return: Walk\\state_form_to_int\\note(state "an occurrence of a name that is no local")
"""
if crlf:
    old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
assert text.count(old) == 2
text = text.replace(old, new)

# the header of the functions of a group
lay("""                    # two places of one name would be two parameters of one name in C: the choice of one by `(i)name` among the inputs of a method is not written yet
                    if: Walk\\state_holder_name_to_size_t\\occurrence(state holder state\\want_name (cast: (size_t) -1) 0 2 0 0) > 1U
                        state\\wanted := state\\want_name
                        Walk\\state_form_to_int\\note(state "two inputs of one name")
                        return: 1
""", """                    # two places of one name are two parameters of the functions: the k-th later one is `lm_<k>_<name>`; an Array or a name of a TYPE of C among them is not written yet
                    again :size_t 0U
                    before_it :size_t 0U
                    while: before_it < index
                        earlier_entry :@PlaceEntry (places_list\\entries + before_it)
                        if: earlier_entry\\name = state\\want_name
                            again := again + 1U
                        before_it := before_it + 1U
                    if: again != 0U && (L1Text\\ctype\\of((cast: (@char) state\\want_name\\storage) length(state\\want_name)) != 0 || (state\\want_head = 0 && (Walk\\state_array_empty_to_int\\empty(state state\\want_cell) != 0 || Walk\\state_formal_to_ref_lmx\\declared(state state\\want_cell) != 0 && Walk\\arena_type_to_int\\array(arena Walk\\state_formal_to_ref_lmx\\declared(state state\\want_cell)) != 0)))
                        state\\wanted := state\\want_name
                        Walk\\state_form_to_int\\note(state "two inputs of one name")
                        return: 1
""")
lay("""                    LowerOut\\text_count_to_int\\spaces(text indent)
                    if: state\\want_head = 0
                        header_kind :int Printer\\arena_place\\field(arena state\\want_cell)
""", """                    LowerOut\\text_count_to_int\\spaces(text indent)
                    if: Walk\\state_size_text_to_int\\mark(state again text) != 0
                        return: 2
                    if: state\\want_head = 0
                        header_kind :int Printer\\arena_place\\field(arena state\\want_cell)
""")

# whether an actual `(i)name := v` names an input
lay("""                pair :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(pair) != 2U || Printer\\arena_place\\field(arena (cast: (@@) pair\\storage)) != Printer\\field\\atom
                    return: 0
                state\\wanted := Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage))
""", """                pair :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(pair) != 2U
                    return: 0
                said_number :size_t 0U
                said_name :@KernelLmx 0
                if: Walk\\state_slot_number_to_int\\parsed(state (cast: (@@) pair\\storage) @said_number @said_name) != 0
                    state\\wanted := said_name
                    state\\found := 0
                    numbered_met :c.NameHit sys.c\\zero(c.NameHit)
                    numbered_met\\level := 2
                    numbered_met\\asked := 1000000
                    Walk\\state_container_limit_into_to_int\\scan(state group (cast: (size_t) -1) @numbered_met)
                    return: (cast: (int) ((cast: (size_t) numbered_met\\hits) > said_number))
                if: Printer\\arena_place\\field(arena (cast: (@@) pair\\storage)) != Printer\\field\\atom
                    return: 0
                state\\wanted := Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage))
""")

# the binding of a call
lay("""                    if: Printer\\arena_place\\field(arena stands) = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(Names\\arena_slot\\lookup(arena stands) ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) stands@)
                        if: length(pair) = 2U && Printer\\arena_place\\field(arena (cast: (@@) pair\\storage)) = Printer\\field\\atom
                            labelled_actual := 1
""", """                    said_number :size_t 0U
                    said_name :@KernelLmx 0
                    if: Printer\\arena_place\\field(arena stands) = Printer\\field\\frame && Walk\\lmx_text_to_int\\among(Names\\arena_slot\\lookup(arena stands) ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) stands@)
                        if: length(pair) = 2U && Printer\\arena_place\\field(arena (cast: (@@) pair\\storage)) = Printer\\field\\atom
                            labelled_actual := 1
                        if: length(pair) = 2U && Walk\\state_slot_number_to_int\\parsed(state (cast: (@@) pair\\storage) @said_number @said_name) != 0
                            labelled_actual := 2
""")
lay("""                        value_cell := (cast: (@@) label_pair\\storage) + 1
                        target := counted
                        probe :size_t 0U
                        while: probe < counted
                            if: (cast: (@KernelLmx) names[probe]) = label
                                target := probe
                            probe := probe + 1U
                        if: target >= counted
                            state\\wanted := label
                            return: Walk\\state_rule_to_int\\refuse(state "the call names an input the method does not have")
""", """                        value_cell := (cast: (@@) label_pair\\storage) + 1
                        if: labelled_actual = 2
                            label := said_name
                        target := counted
                        probe :size_t 0U
                        matched :size_t 0U
                        while: probe < counted
                            if: (cast: (@KernelLmx) names[probe]) = label
                                if: labelled_actual != 2 || matched = said_number
                                    target := probe
                                matched := matched + 1U
                            probe := probe + 1U
                        # «the receiving name is ambiguous» (LMX_semantics 7.2.1): a bare label that two inputs bear
                        if: labelled_actual = 1 && matched > 1U
                            state\\wanted := label
                            return: Walk\\state_rule_to_int\\refuse(state "the name is declared more than once at this level; write (i)name")
                        if: target >= counted
                            state\\wanted := label
                            return: Walk\\state_rule_to_int\\refuse(state "the call names an input the method does not have")
""")
lay("""                # THE CHECKS OF THIS CALL: those of the DATA of the group""", """                # an input whose name another one bears is not looked for under that name: left to its default, it is not written yet
                left :size_t 0U
                while: left < counted
                    if: values[left] = 0
                        sames :size_t 0U
                        other :size_t 0U
                        while: other < counted
                            if: names[other] = names[left]
                                sames := sames + 1U
                            other := other + 1U
                        if: sames > 1U
                            state\\wanted := (cast: (@KernelLmx) names[left])
                            return: Walk\\state_form_to_int\\note(state "an input of a repeated name left to its default")
                    left := left + 1U
                # THE CHECKS OF THIS CALL: those of the DATA of the group""")

open(folder / name, "w", newline="").write(text)

# the interpreter: `(i)name := v` takes the input number i, from 0, among those that bear the name
name = "interpreter.lm2"
text = open(folder / name, newline="").read()
crlf = "\r\n" in text

lay("""        state_group_label_to_size_t:
""", """        # the position among the inputs of the group of the input that is the number-th, from 0, of those named label; their number where there is none
        state_group_label_number_to_size_t:
            state :@InterpreterState
            group :@KernelLmx
            label :@KernelLmx
            number :size_t
            return: size_t
            position:
                seen :size_t 0U
                skip :size_t number
                Interpreter\\state_group_holder_label_seen_to_int\\met(state group group label @seen @skip)
                return: seen
        ---
        state_group_label_to_size_t:
""")
lay("""                seen :size_t 0U
                Interpreter\\state_group_holder_label_seen_to_int\\met(state group group label @seen)
                return: seen
""", """                seen :size_t 0U
                skip :size_t 0U
                Interpreter\\state_group_holder_label_seen_to_int\\met(state group group label @seen @skip)
                return: seen
""")
lay("""            label :@KernelLmx
            seen :@size_t
            return: int
            # the inputs that the cells of holder declare""", """            label :@KernelLmx
            seen :@size_t
            # how many inputs named label are passed over before the one wanted
            skip :@size_t
            return: int
            # the inputs that the cells of holder declare""")
lay("""                        if: Interpreter\\state_group_holder_label_seen_to_int\\met(state group modified label seen) != 0
""", """                        if: Interpreter\\state_group_holder_label_seen_to_int\\met(state group modified label seen skip) != 0
""")
lay("""                                if: label != 0 && Names\\arena_slot\\lookup(arena places + over) = label
                                    return: 1
""", """                                if: label != 0 && Names\\arena_slot\\lookup(arena places + over) = label
                                    if: skip@ = 0U
                                        return: 1
                                    skip@ := skip@ - 1U
""")
lay("""                                        if: named = label
                                            return: 1
""", """                                        if: named = label
                                            if: skip@ = 0U
                                                return: 1
                                            skip@ := skip@ - 1U
""")
lay("""                    label :@KernelLmx 0
                    given :@KernelLmx Names\\arena_slot\\lookup(arena stands)
""", """                    label :@KernelLmx 0
                    # i + 1 of an actual `(i)name := v`, 0 for any other
                    numbered_as :size_t 0U
                    given :@KernelLmx Names\\arena_slot\\lookup(arena stands)
""")
lay("""                        if: length(pair) != 2U || Printer\\arena_place\\field(arena (cast: (@@) pair\\storage)) != Printer\\field\\atom
                            if: length(pair) != 2U || Interpreter\\state_group_position_to_int\\piece_input(state callee\\parent next) = 0
""", """                        said_number :size_t 0U
                        said_name :@KernelLmx 0
                        if: length(pair) = 2U && Walk\\state_slot_number_to_int\\parsed(walking (cast: (@@) pair\\storage) @said_number @said_name) != 0
                            label := said_name
                            numbered_as := said_number + 1U
                            valued := (cast: (@@) pair\\storage) + 1
                        if: numbered_as = 0U && (length(pair) != 2U || Printer\\arena_place\\field(arena (cast: (@@) pair\\storage)) != Printer\\field\\atom)
                            if: length(pair) != 2U || Interpreter\\state_group_position_to_int\\piece_input(state callee\\parent next) = 0
""")
lay("""                        else:
                            label := Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage))
                            valued := (cast: (@@) pair\\storage) + 1
""", """                        else:
                            if: numbered_as = 0U
                                label := Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage))
                                valued := (cast: (@@) pair\\storage) + 1
""")
lay("""                        flow := Interpreter\\state_group_label_to_int\\placed(state named_in label inputs next present @ordered @target)
""", """                        if: numbered_as = 0U
                            flow := Interpreter\\state_group_label_to_int\\placed(state named_in label inputs next present @ordered @target)
                        else:
                            target := Interpreter\\state_group_label_number_to_size_t\\position(state named_in label numbered_as - 1U)
                            if: target >= inputs
                                flow := Interpreter\\state_rule_to_int\\refuse(state "the call names an input the method does not have")
                            else:
                                if: present[target] != 0
                                    flow := Interpreter\\state_rule_to_int\\refuse(state "the call gives one input twice")
                            if: target != next
                                ordered := 0
""")

open(folder / name, "w", newline="").write(text)
