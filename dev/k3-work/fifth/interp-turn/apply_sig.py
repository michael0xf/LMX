# apply_sig.py KERNELFOLDER: the signature test of a value builds its text only where one of its three forms is written (opus's choice of 28 December, the first
# mend of one turn of the interpreted loop: a text was made and freed at every read of a named atom, 7 times a turn)
import io, sys
p = sys.argv[1] + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def one(old, new):
    global s
    assert s.count(old) == 1, (old[:100], s.count(old))
    s = s.replace(old, new)
a = s.index("                    known_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)\n                    if: known_walking != 0\n")
b = s.index("                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame\n                    arrow_name :@KernelLmx", a)
new = '''                    known_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: known_walking != 0
                        said_word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                        # which of the three forms is written here: the signature that a name holds, `signature(x)` or `type(x)`, `satisfies`
                        alone :int 0
                        headed :int 0
                        satisfying :int 0
                        if: Printer\\arena_place\\field(arena slot) = Printer\\field\\atom
                            if: Interpreter\\state_name_to_ref_ref\\visible(state said_word) = 0 && Walk\\state_name_to_int_signature\\only(known_walking said_word) != 0
                                alone := 1
                        if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && said_word != 0 && Walk\\lmx_text_to_int\\among(said_word "signature type") != 0
                            headed := 1
                        if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && said_word != 0 && Printer\\arena_name_word\\equals(arena said_word "satisfies") != 0
                            satisfying := 1
                        # the text of a signature is made only for one of them: a read of an ordinary name asks and goes on
                        if: alone != 0 || headed != 0 || satisfying != 0
                            known_key :@LowerText LowerOut\\to_ref_text\\new()
                            if: known_key = 0
                                return: Interpreter\\flows\\memory
                            known :int 0
                            verdict :int -1
                            if: alone != 0
                                known := Walk\\state_signature_value_to_int\\of(known_walking slot known_key)
                            if: headed != 0
                                asked_cell :@@ (cast: (@@) (cast: (@KernelLmx) slot@)\\storage)
                                placed_here :@@ 0
                                if: Printer\\arena_place\\field(arena asked_cell) = Printer\\field\\atom
                                    placed_here := Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena asked_cell))
                                if: placed_here = 0 || placed_here@ = 0
                                    known := Walk\\state_signature_value_to_int\\of(known_walking slot known_key)
                                else: if: Printer\\arena_name_word\\equals(arena said_word "signature") != 0
                                    # the signature of what a place holds is that of its TYPE; `type(x)` of a place is told by the typed_of branch below
                                    held_shape :@KernelLmx Walk\\state_type_to_ref_lmx_signature\\shape(known_walking Printer\\arena_value\\head(arena (cast: (@byte) placed_here@)))
                                    if: held_shape != 0
                                        known := 2
                                        if: Walk\\state_signature_canonical_to_int\\written(known_walking held_shape known_key) = 0
                                            known := 1
                            if: satisfying != 0
                                verdict := Walk\\state_signature_value_to_int\\satisfied(known_walking slot known_key)
                            signature_of :@KernelLmx 0
                            if: known = 1
                                signature_of := Names\\arena_bytes_count\\intern(arena known_key\\bytes known_key\\used)
                            LowerOut\\text_to_int\\release(known_key)
                            if: known = 2 || verdict = -2
                                return: Interpreter\\state_rule_to_int\\refuse(state "this signature is not interpreted yet")
                            if: known = 1 || verdict >= 0
                                signed_value :@StaticValue state\\answer
                                signed_value\\state := Static\\states\\known
                                signed_value\\negative := 0
                                signed_value\\floating := 0
                                signed_value\\exponent := 0
                                if: known = 1
                                    if: signature_of = 0
                                        return: Interpreter\\flows\\memory
                                    signed_value\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                                    signed_value\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) signature_of))
                                else:
                                    signed_value\\type := Literal\\arena_spelled\\system(arena "int")
                                    signed_value\\magnitude := (cast: (ulonglong) verdict)
                                return: Interpreter\\flows\\next
'''
s = s[:a] + new + s[b:]
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok the signature test without a text for an ordinary name")
