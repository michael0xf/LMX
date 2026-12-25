#!/usr/bin/env python3
# repeated (examples, 25 December 2026; item 28 part 2, the locals). The translator reads and writes `(i)name` of a local declared more than once: the
# occurrence i, from 0, of the nearest level that declares the name. Occurrence 0 keeps its word in C, the k-th later one is `lm_<k>_<name>`; a program
# with no repetition gets the same text. Places of the DATA and inputs are not written yet. Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new, count=1):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == count, (name, old, text.count(old))
    texts[name] = text.replace(old, new)


# the record of one lookup says which occurrence is asked
lay("layout.lm2", """            level :int, hits :int, unknown :int
""", """            level :int, hits :int, unknown :int
            # which occurrence of the name is asked, `(i)name`: i + 1; 0 where the name stands bare
            asked :int
""")

lay("walk.lm2", """            hit:
                if: into\\hits = 0
                    into\\type := state\\found
""", """            hit:
                wanted_hit :int 0
                if: into\\asked > 0
                    wanted_hit := into\\asked - 1
                if: into\\hits = wanted_hit
                    into\\type := state\\found
""")

lay("walk.lm2", """                while: entry != 0U && into\\hits < hits_before + 2
""", """                while: entry != 0U && into\\hits < hits_before + 2 + into\\asked
""")

lay("walk.lm2", """                if: into\\hits > 1 || state\\ambiguous != 0
                    state\\rule := "a name declared more than once at one level is ambiguous without an occurrence (B5)"
                    return: 3
""", """                if: into\\asked > 0 && into\\hits < into\\asked
                    return: 3
                if: into\\asked = 0 && (into\\hits > 1 || state\\ambiguous != 0)
                    state\\rule := "a name declared more than once at one level is ambiguous without an occurrence (B5)"
                    return: 3
""")

lay("walk.lm2", """                if: ended != 3 && into\\owner != 0
""", """                if: ended != 3 && into\\owner != 0 && into\\asked = 0
""")

# the lookup of a word `(i)name`, and the C name of a local that a statement declares
lay("walk.lm2", """        state_to_ref_type:
""", """        state_slot_into_to_int:
            state :@WalkState
            slot :@@
            into :@NameHit
            return: int
            # `(i)name` standing in the cell at slot: the occurrence i, from 0, of the declarations of name at the nearest level that declares it, into the record into, the name into state
            # wanted. 1 found, a local; 0 the cell holds no such word; 2 the word is found and is not written yet (no local of the method, or its TYPE is not known); 3 the level has no such occurrence
            occurrence:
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
                number :int 0
                at :size_t 0U
                while: at < length(digits)
                    digit :char ((cast: (@char) digits\\storage))[at]
                    if: digit < '0' || digit > '9' || number > 1000
                        return: 0
                    number := number * 10 + (cast: (int) (digit - '0'))
                    at := at + 1U
                state\\wanted := name
                state\\found := 0
                into\\asked := number + 1
                seen :int Walk\\state_into_to_int\\find(state into)
                state\\wanted := name
                if: seen = 3
                    return: 3
                if: seen != 1 || into\\place != 1
                    return: 2
                return: 1
        ---
        state_name_size_to_size_t:
            state :@WalkState
            name :@KernelLmx
            limit :size_t
            return: size_t
            # how many declarations of name the list of the statement holds before its cell number limit, those of its blocks and modifiers among them
            earlier:
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\asked := 1000000
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                state\\wanted := name
                Walk\\state_container_limit_into_to_int\\scan(state state\\list limit @met)
                state\\wanted := kept_wanted
                state\\found := kept_found
                return: (cast: (size_t) met\\hits)
        ---
        state_size_text_to_int:
            state :@WalkState
            number :size_t
            text :@LowerText
            return: int
            # what stands before the word of a local that is the number-th later declaration of its name at its level, `lm_<number>_`, so that each occurrence has a place of its own in C;
            # nothing for the first one. 0 written, 1 where memory is short
            mark:
                if: number = 0U
                    return: 0
                if: LowerOut\\text_word_to_int\\add(text "lm_") != 0 || LowerOut\\text_number_to_int\\write(text number) != 0 || LowerOut\\text_char_to_int\\put(text '_') != 0
                    return: 1
                return: 0
        ---
        state_name_text_to_int:
            state :@WalkState
            name :@KernelLmx
            text :@LowerText
            return: int
            # the name of the local that the statement at state index of state list declares, as C holds it. 0 written, 1 where memory is short
            declared:
                number :size_t Walk\\state_name_size_to_size_t\\earlier(state name state\\index)
                if: Walk\\state_size_text_to_int\\mark(state number text) != 0
                    return: 1
                return: LowerOut\\text_name_to_int\\add(text name)
        ---
        state_to_ref_type:
""")

# the TYPE of `(i)name`
lay("walk.lm2", """                if: field = Printer\\field\\square
                    # what the square stands after is told by the shadow (state wanted)
""", """                if: field = Printer\\field\\composite
                    return: chosen_occurrence()
                if: field = Printer\\field\\square
                    # what the square stands after is told by the shadow (state wanted)
""")

lay("walk.lm2", """            # a literal is of the TYPE it is written with: a number that stays as written of the TYPE its digits give,""", """            # `(i)name`: a local, of the TYPE that its occurrence was declared with
            chosen_occurrence:
                met :c.NameHit sys.c\\zero(c.NameHit)
                asked :int Walk\\state_slot_into_to_int\\occurrence(state slot @met)
                if: asked = 0
                    return: Walk\\state_form_to_int\\note(state "operand_field")
                if: asked = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                if: asked != 1
                    return: Walk\\state_form_to_int\\note(state "an occurrence of a name that is no local")
                out\\type := state\\found
                out\\sort := Operations\\sorts\\value
                state\\rule := "a word is of the TYPE it was declared with"
                return: 0
            # a literal is of the TYPE it is written with: a number that stays as written of the TYPE its digits give,""")

# its text
lay("walk.lm2", """                if: field = Printer\\field\\atom
                    return: word()
                if: field = Printer\\field\\group
                    return: grouped()
                if: field = Printer\\field\\frame
                    return: framed()
                if: field = Printer\\field\\square
                    return: square()
""", """                if: field = Printer\\field\\atom
                    return: word()
                if: field = Printer\\field\\group
                    return: grouped()
                if: field = Printer\\field\\frame
                    return: framed()
                if: field = Printer\\field\\composite
                    return: chosen_occurrence()
                if: field = Printer\\field\\square
                    return: square()
""")

lay("walk.lm2", """            # an index, `slots[i]`: the Frame is named by its base and the bracket""", """            # `(i)name`: the word of that occurrence of the local
            chosen_occurrence:
                met :c.NameHit sys.c\\zero(c.NameHit)
                asked :int Walk\\state_slot_into_to_int\\occurrence(state slot @met)
                if: asked = 0
                    return: Walk\\state_form_to_int\\note(state "operand_field")
                if: asked = 3
                    return: Walk\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                if: asked != 1
                    return: Walk\\state_form_to_int\\note(state "an occurrence of a name that is no local")
                if: Walk\\state_size_text_to_int\\mark(state (cast: (size_t) (met\\asked - 1)) text) != 0
                    return: 2
                if: LowerOut\\text_name_to_int\\add(text state\\wanted) != 0
                    return: 2
                return: 0
            # an index, `slots[i]`: the Frame is named by its base and the bracket""")

# every line of one declaration writes its own name
name = "walk.lm2"
text = texts[name]
start = text.index("\n            declaration:\n")
end = text.index("\n        state_head_text_to_int:", start)
part = text[start:end]
old = "LowerOut\\text_name_to_int\\add(text declared_name)"
assert part.count(old) == 4, part.count(old)
texts[name] = text[:start] + part.replace(old, "Walk\\state_name_text_to_int\\declared(state declared_name text)") + text[end:]

# a record (`a :int 2`): the writes of its name, and the text of the record as a whole, which begins with the name
text = texts[name]
start = text.index("\n                if: field = Printer\\field\\record\n                    # a text of the root")
end = text.index("\n                if: field = Printer\\field\\group\n", start)
part = text[start:end]
old = "LowerOut\\text_name_to_int\\add(text name)"
assert part.count(old) == 5, part.count(old)
part = part.replace(old, "Walk\\state_name_text_to_int\\declared(state name text)")
old = "                    if: name != 0 && L1Text\\ctype\\of((cast: (@char) name\\storage) length(name)) != 0\n"
new = """                    later :size_t 0U
                    if: name != 0 && length(spelled) >= length(name) && Memory\\left_right_count\\compare((cast: (@char) spelled\\storage) (cast: (@char) name\\storage) length(name)) = 0
                        later := Walk\\state_name_size_to_size_t\\earlier(state name state\\index)
                    if: Walk\\state_size_text_to_int\\mark(state later text) != 0
                        return: 2
                    if: later = 0U && name != 0 && L1Text\\ctype\\of((cast: (@char) name\\storage) length(name)) != 0
"""
assert part.count(old) == 1
part = part.replace(old, new)
texts[name] = text[:start] + part + text[end:]

# a block that declares (`int: a := 4, b`): its statement is one before the limit while it is written, so the ordinal is the declarations before it and the members before
lay(name, """                    LowerOut\\text_count_to_int\\spaces(text indent)
                    LowerOut\\text_name_to_int\\add(text label)
""", """                    LowerOut\\text_count_to_int\\spaces(text indent)
                    later :size_t Walk\\state_name_size_to_size_t\\earlier(state label state\\index - 1U)
                    before_it :size_t 0U
                    while: before_it < at
                        if: Walk\\state_member_to_ref_lmx\\declared(state block before_it) = label
                            later := later + 1U
                        before_it := before_it + 1U
                    if: Walk\\state_size_text_to_int\\mark(state later text) != 0
                        return: 2
                    LowerOut\\text_name_to_int\\add(text label)
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
