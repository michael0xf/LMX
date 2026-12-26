#!/usr/bin/env python3
# form 3, the interpreter (examples, 25 December 2026; way B of fable_pc): a held declaration that a method runs declares its place in the frame of that method, its value computed
# where it is written (LMX_semantics 7.7, :1262). A second run writes the same place (:902). Usage: apply_b.py KERNELFOLDER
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


lay("layout.lm2", """            supplied_to :@InterpreterFrame
""", """            supplied_to :@InterpreterFrame
            # while a method runs a held declaration: the frame where it is written, and the frame of the method that runs it, which takes the place it declares
            declare_from :@InterpreterFrame
            declare_into :@InterpreterFrame
""")

lay("interpreter.lm2", """                            state\\frame := (cast: (@InterpreterFrame) entry[1])
                            ran :int Interpreter\\state_slot_to_int\\performed(state (cast: (@@) entry[0]))
                            state\\frame := caller_frame
""", """                            state\\frame := (cast: (@InterpreterFrame) entry[1])
                            # a piece that is one declaration declares in the frame of the method that runs it (LMX_semantics 7.7)
                            kept_from :@InterpreterFrame state\\declare_from
                            kept_into :@InterpreterFrame state\\declare_into
                            if: Builder\\list_place_to_int\\cell(state\\list (cast: (@@) entry[0])) = Builder\\cells\\declaration
                                state\\declare_from := state\\frame
                                state\\declare_into := caller_frame
                            ran :int Interpreter\\state_slot_to_int\\performed(state (cast: (@@) entry[0]))
                            state\\declare_from := kept_from
                            state\\declare_into := kept_into
                            state\\frame := caller_frame
""")

lay("interpreter.lm2", """            declare:
                arena :@KernelArena state\\arena
                frame :@InterpreterFrame state\\frame
""", """            declare:
                arena :@KernelArena state\\arena
                frame :@InterpreterFrame state\\frame
                if: state\\declare_into != 0 && frame = state\\declare_from
                    frame := state\\declare_into
""")

# `step :@` is the input that `@: step` declares: it takes a held declaration as the block form does
lay("interpreter.lm2", """                                if: seen@ = position
                                    return: 0
                                seen@ := seen@ + 1U
""", """                                if: seen@ = position
                                    pointed_name :@KernelLmx 0
                                    pointed_head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena places + over @pointed_name)
                                    # with no value it is held as a record: its TYPE is told as the writer tells it
                                    if: pointed_head = 0 && Printer\\arena_place\\field(arena places + over) = Printer\\field\\record
                                        pointed_name := Names\\arena_slot\\lookup(arena places + over)
                                        pointed_head := Printer\\arena_record_part_to_ref_lmx\\text(arena Printer\\arena_slot_to_ref_byte\\recorded(arena places + over) Printer\\part\\type 0U)
                                    if: pointed_head != 0 && pointed_name != 0 && Printer\\arena_name_word\\equals(arena pointed_head "@") != 0
                                        return: 1 + Interpreter\\state_group_label_marker_to_int\\called_in(state group pointed_name)
                                    return: 0
                                seen@ := seen@ + 1U
""")

# the places a held declaration made in the running method are seen by the pieces it runs, the body above all (LMX_semantics :1260, the joined namespace)
lay("layout.lm2", """            links :@InterpreterLink
""", """            links :@InterpreterLink
            # the places, by their number, that a held declaration declared in this frame
            joined :ulonglong
""")
lay("layout.lm2", """            declare_from :@InterpreterFrame
""", """            declare_from :@InterpreterFrame
            # the frame of the method that runs a piece now: its joined places are seen by the piece
            joining :@InterpreterFrame
""")
lay("interpreter.lm2", """                            kept_into :@InterpreterFrame state\\declare_into
""", """                            kept_into :@InterpreterFrame state\\declare_into
                            kept_joining :@InterpreterFrame state\\joining
                            state\\joining := caller_frame
""")
lay("interpreter.lm2", """                            state\\declare_from := kept_from
""", """                            state\\joining := kept_joining
                            state\\declare_from := kept_from
""")
lay("interpreter.lm2", """                    at := at\\parent
                return: 0
            # where no frame holds the name, the declared source in the graph""", """                    at := at\\parent
                of :@InterpreterFrame state\\joining
                if: of != 0
                    of_slots :@@ (cast: (@@) of\\places\\storage)
                    of_at :size_t 0U
                    while: of_at < of\\used && of_at < 64U
                        if: (of\\joined & ((cast: (ulonglong) 1) << of_at)) != 0ULL && of\\level[of_at] != 0 && Names\\arena_slot\\lookup(state\\arena of_slots + of_at) = name
                            return: of_slots + of_at
                        of_at := of_at + 1U
                return: 0
            # where no frame holds the name, the declared source in the graph""")
# the place made by a held declaration stands at the method's own level and is marked as joined
lay("interpreter.lm2", """                        frame\\level[position] := frame\\depth
                        return: Interpreter\\flows\\next
                    position := position + 1U
""", """                        frame\\level[position] := frame\\depth
                        if: frame != state\\frame
                            frame\\level[position] := 1
                        return: Interpreter\\flows\\next
                    position := position + 1U
""")
lay("interpreter.lm2", """                frame\\level[frame\\used] := frame\\depth
                frame\\used := frame\\used + 1U
""", """                frame\\level[frame\\used] := frame\\depth
                if: frame != state\\frame
                    frame\\level[frame\\used] := 1
                    if: frame\\used < 64U
                        frame\\joined := frame\\joined | ((cast: (ulonglong) 1) << frame\\used)
                frame\\used := frame\\used + 1U
""")
# `parent` of a held declaration: the Structure where it is written (LMX_semantics :1264)
lay("interpreter.lm2", """                child :@StaticValue state\\answer
                if: Interpreter\\state_type_to_int\\header(state child\\type) = 0""", """                child :@StaticValue state\\answer
                held_at :size_t 0U
                while: held_at < state\\codes_count
                    if: (cast: (ulonglong) (cast: (uintptr_t) state\\codes[held_at])) = child\\magnitude
                        one :@@ (cast: (@@) state\\codes[held_at])
                        written_cell :@@ (cast: (@@) one[0])
                        written :@KernelLmx (cast: (@KernelLmx) written_cell@)
                        child\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        child\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) written\\parent))
                        return: Interpreter\\flows\\next
                    held_at := held_at + 1U
                if: Interpreter\\state_type_to_int\\header(state child\\type) = 0""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
