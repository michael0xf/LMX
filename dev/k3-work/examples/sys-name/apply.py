#!/usr/bin/env python3
# sys-name (examples, 25 December 2026; over 9685b27632). `sys.name(identifier)` gives the bytes of one written identifier, declared or not, and looks nothing up (LMX_semantics 13.8, :2380).
# Usage: apply.py KERNELFOLDER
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


lay("walk.lm2", """        state_sys_to_ref_lmx:
""", """        state_identifier_to_ref_lmx:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the written identifier that the call at slot, `sys.name(identifier)`, is given: its one actual where that is a word; 0 where it is none
            written:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 1U || Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) != Printer\\field\\atom
                    return: 0
                return: Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))
        ---
        state_sys_to_ref_lmx:
""")

# its TYPE: an Array of char
lay("walk.lm2", """                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
""", """                # `sys.name(identifier)` reads no variable and calls nothing: the bytes of the word as it is written (LMX_semantics 13.8)
                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sys.name") != 0 && Walk\\state_identifier_to_ref_lmx\\written(state slot) != 0
                    out\\type := Types\\arena_to_ref_lmx\\characters(arena)
                    out\\sort := Operations\\sorts\\value
                    state\\rule := "sys.name gives the bytes of a written identifier (LMX_semantics 13.8)"
                    return: 0
                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
""")

# its text: the string of those bytes
lay("walk.lm2", """                if: name != 0 && Walk\\lmx_text_to_int\\among(name "var[]") != 0
                    return: indexed_text()
""", """                if: name != 0 && Walk\\lmx_text_to_int\\among(name "var[]") != 0
                    return: indexed_text()
                if: name != 0 && Walk\\lmx_text_to_int\\among(name "sys.name") != 0 && Walk\\state_identifier_to_ref_lmx\\written(state slot) != 0
                    said :@KernelLmx Walk\\state_identifier_to_ref_lmx\\written(state slot)
                    said_bytes :@char (cast: (@char) said\\storage)
                    if: LowerOut\\text_char_to_int\\put(text '"') != 0
                        return: 2
                    said_at :size_t 0U
                    while: said_at < length(said)
                        said_byte :char said_bytes[said_at]
                        if: (said_byte = '"' || said_byte = '\\\\') && LowerOut\\text_char_to_int\\put(text '\\\\') != 0
                            return: 2
                        if: LowerOut\\text_char_to_int\\put(text said_byte) != 0
                            return: 2
                        said_at := said_at + 1U
                    if: LowerOut\\text_char_to_int\\put(text '"') != 0
                        return: 2
                    return: 0
""")

# a char Array declared from it takes it as a written text, not as another Array to copy
lay("walk.lm2", """                        given_array :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state given_last)
                        if: given_array != 0
""", """                        given_array :@KernelLmx Walk\\state_array_of_to_ref_lmx\\of(state given_last)
                        named_text :int (cast: (int) (Printer\\arena_place\\field(arena given_last) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena given_last) != 0 && Walk\\lmx_text_to_int\\among(Names\\arena_slot\\lookup(arena given_last) "sys.name") != 0 && Walk\\state_identifier_to_ref_lmx\\written(state given_last) != 0))
                        if: given_array != 0 && named_text = 0
""")

# the written text that was read is no value the translator cannot read
lay("walk.lm2", """                    if: source_cell = 0 && given_parts = 3U && given_last != 0 && (""", """                    if: source_cell = 0 && chars_text = 0 && given_parts = 3U && given_last != 0 && (""")

# the interpreter: the same bytes, the address of the first of them as a written text is given (the spelling of a name ends with a zero byte)
lay("interpreter.lm2", """                if: (callee = 0 || callee\\parent = 0) && Printer\\arena_name_word\\equals(arena word "linear") != 0 && length(holder) = 1U
""", """                # `sys.name(identifier)`: the bytes of the written word, which is not looked up (LMX_semantics 13.8)
                if: (callee = 0 || callee\\parent = 0) && Printer\\arena_name_word\\equals(arena word "sys.name") != 0 && length(holder) = 1U && Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) = Printer\\field\\atom
                    said :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))
                    of_one :@KernelLmx Builder\\arena_type_count\\pointers(arena Literal\\arena_spelled\\system(arena "char") 1U 0)
                    if: said = 0 || of_one = 0
                        return: Interpreter\\flows\\memory
                    state\\answer\\state := Static\\states\\known
                    state\\answer\\negative := 0
                    state\\answer\\floating := 0
                    state\\answer\\type := of_one
                    state\\answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) said\\storage))
                    return: Interpreter\\flows\\next
                if: (callee = 0 || callee\\parent = 0) && Printer\\arena_name_word\\equals(arena word "linear") != 0 && length(holder) = 1U
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
