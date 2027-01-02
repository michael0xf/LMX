"""A Structure declares no variables of its own TYPE, on the letter road too (mac-opus, 2 January 2027), over the 234in tree.

The book: «An ordinary user Structure does not declare variables of its own type» (LMX_grammar 1.1), «Variables holding structured values use
`lmx` or typed pointers» (LMX_semantics 5.5), docs/DECISIONS.md. The translator refused it (11) in some of the places; the interpreter took
`own :Model` in silence, as a field, a local, an input, under `independent` and as `a :T`.

1. The words are one method, Names to_ref_char own_type: the translator's three places and the interpreter say the same ones, with the
   sections of the book in place of line numbers.
2. The interpreter asks ONE thing where a place is made (state_slot_name_record_to_int declare): is the TYPE of the record a Structure of
   the source itself, no pointer to it. So a field, a local, an input and `a :T` are closed together; an element of an Array of Structures
   is no declared place and does not pass there. A record of the registry of C is a TYPE of that shape too and stands in its place.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over base234/234in)
"""

import pathlib
import sys

kernel = pathlib.Path(sys.argv[1]) / "lmx-dev" / "kernel-3" / "kernel"


def edit(path, old, new, count=1):
    text = path.read_text()
    if text.count(old) == 0 and text.count(new) >= count:
        return  # the tree says it already
    assert text.count(old) == count, (path.name, text.count(old), old)
    path.write_text(text.replace(old, new))


names = kernel / "names.lm2"
edit(names,
     '            bare_letter:\n'
     '                return: "a bare name of executed code has a letter outside the Greek letters of grammar 1.2: write the name in backquotes"\n',
     '            bare_letter:\n'
     '                return: "a bare name of executed code has a letter outside the Greek letters of grammar 1.2: write the name in backquotes"\n'
     '            # the one text of «a Structure declares no variables of its own TYPE»: the translator\'s three places and the interpreter\'s one say it\n'
     '            own_type:\n'
     '                return: "a Structure declares no variables of its own TYPE: write a pointer (h :@Holder) or lmx (LMX_grammar 1.1, LMX_semantics 5.5)"\n')

walk = kernel / "walk.lm2"
edit(walk,
     'Walk\\state_rule_to_int\\refuse(state "a Structure declares no variables of its own TYPE: write a pointer (h :@Holder) or lmx '
     '(LMX_grammar :136, LMX_semantics :408)")',
     'Walk\\state_rule_to_int\\refuse(state Names\\to_ref_char\\own_type())', 3)

interp = kernel / "interpreter.lm2"
edit(interp,
     '            # 1 where the TYPE is `@KernelLmx`, a pointer to the header of a Structure, by the registry of C or as `lmx`\n'
     '            header:\n',
     '            # 1 where the TYPE is a Structure of the source ITSELF, no pointer to it: a place of it would be a variable of the Structure\'s own\n'
     '            # TYPE. A record of the registry of C has a TYPE of the same shape and is none: it stands in its place\n'
     '            own_structure:\n'
     '                arena :@KernelArena state\\arena\n'
     '                if: type = 0 || type = Types\\arena_to_ref_lmx\\structure(arena) || pointered() != 0\n'
     '                    return: 0\n'
     '                held :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)\n'
     '                if: held\\family != Types\\arena_to_ref_lmx\\structure(arena) || held\\target = 0\n'
     '                    return: 0\n'
     '                return: (cast: (int) (Interpreter\\state_type_to_ref_lmx_record\\registered(state Builder\\arena_type_count\\pointers(arena type 1U 0)) = 0))\n'
     '            # 1 where the TYPE is `@KernelLmx`, a pointer to the header of a Structure, by the registry of C or as `lmx`\n'
     '            header:\n')

edit(interp,
     '                    return: Interpreter\\state_rule_to_int\\refuse(state Names\\to_ref_char\\bare_letter())\n'
     '                if: state\\declare_into != 0 && frame = state\\declare_from\n',
     '                    return: Interpreter\\state_rule_to_int\\refuse(state Names\\to_ref_char\\bare_letter())\n'
     '                # A STRUCTURE DECLARES NO VARIABLES OF ITS OWN TYPE (LMX_grammar 1.1, LMX_semantics 5.5), asked here, where a place is made, of the TYPE\n'
     '                # it came to: a field, a local, an input and `a :T` alike. An element of an Array of Structures is no declared place and does not come here\n'
     '                if: record != 0 && Interpreter\\state_type_to_int\\own_structure(state Records\\value\\type_of(record)) != 0\n'
     '                    return: Interpreter\\state_rule_to_int\\refuse(state Names\\to_ref_char\\own_type())\n'
     '                if: state\\declare_into != 0 && frame = state\\declare_from\n')
print("a Structure declares no variables of its own TYPE: one test where a place is made, one name for the words")
