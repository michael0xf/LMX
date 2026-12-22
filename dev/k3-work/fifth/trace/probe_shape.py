# turns the probe into a printer of the built graph's cells: kind, name, what the cell holds (restore the probe after)
import io
p='dev/k3-work/fifth/probe/fifth_probe.lm2'
s=io.open(p,encoding='utf-8',newline='').read()
a="""                dump :@char GraphDump\\arena_structure\\print(own document\\root)
                if: dump != 0
                    Platform\\text\\line(dump)
"""
assert a in s
s=s.replace(a,"""                if: FifthProbe\\arena_structure_depth_to_int\\shape(own document\\root 0U) != 0
                    return: 2
""")
s=s.replace("""    root_path_to_int:
""","""    arena_structure_depth_to_int:
        arena :@KernelArena
        structure :@KernelLmx
        depth :size_t
        return: int
        shape:
            cells :@@ (cast: (@@) structure\\storage)
            at :size_t 0U
            while: at < length(structure)
                line :@LowerText LowerOut\\to_ref_text\\new()
                if: line = 0
                    return: 1
                LowerOut\\text_count_to_int\\spaces(line depth * 4U)
                kind :int Printer\\arena_place\\field(arena cells + at)
                LowerOut\\text_number_to_int\\write(line (cast: (size_t) kind))
                LowerOut\\text_char_to_int\\put(line ' ')
                name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                if: name != 0 && Records\\value\\type_of((cast: (@byte) name)) = Types\\arena_to_ref_lmx\\characters(arena)
                    LowerOut\\text_lmx_to_int\\add(line name)
                held :@byte (cast: (@byte) cells[at])
                LowerOut\\text_word_to_int\\add(line " | ")
                if: held = 0
                    LowerOut\\text_word_to_int\\add(line "null")
                else:
                    if: Records\\value\\type_of(held) = Types\\arena_to_ref_lmx\\structure(arena)
                        LowerOut\\text_word_to_int\\add(line "structure ")
                        LowerOut\\text_number_to_int\\write(line length((cast: (@KernelLmx) held)))
                    else:
                        typed :@KernelLmx Records\\value\\type_of(held)
                        if: typed = Types\\arena_to_ref_lmx\\name(arena)
                            LowerOut\\text_word_to_int\\add(line "name")
                        if: typed = Literal\\arena_spelled\\system(arena "int")
                            LowerOut\\text_word_to_int\\add(line "int")
                Platform\\text_count\\line(line\\bytes line\\used)
                if: held != 0 && Records\\value\\type_of(held) = Types\\arena_to_ref_lmx\\structure(arena) && depth < 8U && kind != Printer\\field\\composite
                    if: FifthProbe\\arena_structure_depth_to_int\\shape(arena (cast: (@KernelLmx) held) depth + 1U) != 0
                        return: 1
                at := at + 1U
            return: 0
    ---
    root_path_to_int:
""")
io.open(p,'w',encoding='utf-8',newline='').write(s)
