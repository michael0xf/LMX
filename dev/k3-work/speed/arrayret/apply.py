# speed, 29 December, over refs/opus/232L: a result `@[]@` (a pointer to an Array) was written into C with the word of its postfix `@` (`var@`), in the method's
# prototype and in its thunk. It is a pointer to an Array: written as the other Array results, `@KernelLmx`. apply.py KERNEL_FOLDER
import sys
p = sys.argv[1] + "/walk.lm2"; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
a = """                            result_name :@KernelLmx Names\\arena_slot\\lookup(arena result_cell)
                            if: named_result != 0
                                result_name := named_result
                                pointers := 0U
                            # a head of an Array that no TYPE described is no word either: it is refused and never printed
"""
assert s.count(a) == 1, s.count(a)
b = a.replace("""                            # a head of an Array""", """                            # `@[]@`: the postfix `@` of an Array heads the cell: a pointer to an Array, written as the other Array results
                            if: named_result = 0 && Printer\\arena_place\\field(arena result_cell) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena result_name "var@") != 0
                                LowerOut\\text_count_to_int\\spaces(text indent)
                                if: LowerOut\\text_word_to_int\\add(text "@KernelLmx") != 0
                                    return: 2
                                return: 0
                            # a head of an Array""")
s = s.replace(a, b)
c = "                            if: array_owned != 0 || Walk\\state_model_to_ref_lmx\\of_type(state described_own 0) != 0 || Walk\\state_array_pointer_to_int\\is(state described_own) != 0\n"
assert s.count(c) == 1, s.count(c)
# the header writer of a group (state_holder_text_to_int own) has its own copy of the result line
s = s.replace(c, "                            if: named_result = 0 && Printer\\arena_place\\field(arena result_cell) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena result_cell) \"var@\") != 0\n                                array_owned := 1\n" + c)
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
