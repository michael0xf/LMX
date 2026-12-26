#!/usr/bin/env python3
# label (examples, 25 December 2026; over 05ae3c39d2): in an argument list `label := name :TYPE value` is `label := (name :TYPE value)`, one operand (LMX_semantics 7.7, :1253, :1256;
# grammar :836, :1154 «`:TYPE` adjoins the type and is separated from the name and value»). Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (name, old, text.count(old))
    texts[name] = text.replace(old, new)


# the reader: behind `label := name`, in brackets or on the line that opened the list, the colon of the TYPE begins the declaration of that name
lay("reader.lm2", """                if: at = 0U || Text\\value\\is_horizontal_space(text[at - 1U]) = 0 || last = 0 || ops\\waiting != 0 || ops\\holder != 0
                    return: bare()
""", """                # `label := name :TYPE value` among arguments: the word before the colon is the right operand of `:=`, and it is still the name of a declaration
                labelled :int 0
                if: last != 0 && ops\\waiting = 0 && ops\\holder != 0 && (text[state\\open\\opened] = '(' || state\\open\\line = state\\line)
                    assigned :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) ops\\holder))
                    if: assigned != 0 && length(assigned) = 2U && Printer\\arena_name_word\\equals(state\\arena assigned ":=") != 0 && length(ops\\holder) = 2U && (((cast: (@@) ops\\holder\\storage))[1]) = (cast: (@) last)
                        labelled := 1
                if: at = 0U || Text\\value\\is_horizontal_space(text[at - 1U]) = 0 || last = 0 || ops\\waiting != 0 || (ops\\holder != 0 && labelled = 0)
                    return: bare()
""")

# the builder: the pair behind a `label := name` is settled with that name, and the declaration it makes is the right operand of the label
lay("builder.lm2", """                slots :@@ (cast: (@@) structure\\storage)
                i :size_t 0U
                while: i < length(structure)
                    # the TYPE of the cell is asked first: only a Structure may be the Frame of a pair, and only its name is looked up, once: a cell whose name carries no
                    # colon declares nothing, and the pair is not read at it
""", """                slots :@@ (cast: (@@) structure\\storage)
                # `label := name :TYPE value`: the label's Frame stands before the Frame the colon names; the pair is `name` and that Frame, and the declaration is the label's value
                k :size_t 0U
                while: k + 1U < length(structure)
                    if: Builder\\arena_slot_to_int\\declaring(arena @slots[k + 1U]) != 0 && Records\\value\\type_of((cast: (@byte) slots[k])) = Types\\arena_to_ref_lmx\\structure(arena)
                        word :@KernelLmx Names\\arena_slot\\lookup(arena @slots[k])
                        label :@KernelLmx (cast: (@KernelLmx) slots[k])
                        if: word != 0 && length(word) = 2U && Printer\\arena_name_word\\equals(arena word ":=") != 0 && length(label) = 2U
                            sides :@@ (cast: (@@) label\\storage)
                            if: Records\\value\\type_of((cast: (@byte) sides[1])) = Types\\arena_to_ref_lmx\\name(arena)
                                whole :@ slots[k]
                                slots[k] := sides[1]
                                labelled_status :int 0
                                made_pair :int Builder\\arena_structure_index_status_to_int\\settled(arena structure k + 1U @labelled_status)
                                if: made_pair = 3
                                    return: labelled_status
                                if: made_pair = 1
                                    sides[1] := slots[k]
                                    # only a Structure or a text has a parent: a record of a number is its bytes
                                    of_made :@KernelTypeFields (cast: (@KernelTypeFields) (Records\\value\\type_of((cast: (@byte) sides[1])))\\storage)
                                    if: of_made\\family = Types\\arena_to_ref_lmx\\structure(arena) || of_made\\family = Types\\arena_to_ref_lmx\\characters(arena)
                                        sys.changeParent((cast: (@KernelLmx) sides[1]) label)
                                slots[k] := whole
                    k := k + 1U
                i :size_t 0U
                while: i < length(structure)
                    # the TYPE of the cell is asked first: only a Structure may be the Frame of a pair, and only its name is looked up, once: a cell whose name carries no
                    # colon declares nothing, and the pair is not read at it
""")

# the writer: that declaration on the right of `:=` is written as it stands among arguments, so the text of the graph reads back
lay("writer.lm2", """                if: kind = Printer\\field\\comment || kind = Printer\\field\\record || kind = Printer\\field\\declaration || kind = Printer\\field\\string_mark
                    state\\page\\failed := Writer\\failure\\shape
                    return
""", """                named_value :int 0
                if: (kind = Printer\\field\\record || kind = Printer\\field\\declaration) && at = 1U && length(parent\\node) = 2U
                    sign_of :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) parent\\node))
                    if: sign_of != 0 && length(sign_of) = 2U && Printer\\arena_name_word\\equals(arena sign_of ":=") != 0
                        named_value := 1
                if: named_value = 0 && (kind = Printer\\field\\comment || kind = Printer\\field\\record || kind = Printer\\field\\declaration || kind = Printer\\field\\string_mark)
                    state\\page\\failed := Writer\\failure\\shape
                    return
""")

# and a record may stand there: the single form `name :TYPE value` is one operand on the line of the label
lay("writer.lm2", """                if: role = Writer\\role\\operation || role = Writer\\role\\assigned
                    return: 0
""", """                if: role = Writer\\role\\operation && length(form\\node) = 2U
                    of_sign :@KernelLmx Names\\arena_address\\lookup(state\\page\\arena (cast: (@) form\\node))
                    if: of_sign != 0 && length(of_sign) = 2U && Printer\\arena_name_word\\equals(state\\page\\arena of_sign ":=") != 0
                        return: 1
                if: role = Writer\\role\\operation || role = Writer\\role\\assigned
                    return: 0
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
