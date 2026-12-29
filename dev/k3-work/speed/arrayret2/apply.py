# speed, 29 December, over 233E: after type-at the result `@[]@` is no `var@` form; its head is a chain of parts, no word of C (`lm_out :@@[]@`, refused). A result
# whose head has `[` (or is no word) is the address of the Array, written `@KernelLmx` as the other Array results. apply.py KERNEL_FOLDER
import sys
p = sys.argv[1] + "/walk.lm2"
s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
TEST = "result_name != 0 && (Records\\value\\type_of((cast: (@byte) result_name)) != Types\\arena_to_ref_lmx\\characters(arena) || c.memchr((cast: (@char) result_name\\storage) '[' length(result_name)) != 0)"
def edit(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
# the header lines of a method
a = """                            result_name := Walk\\state_name_to_ref_lmx\\c_word(state result_name)
                            if: result_name = 0 || length(result_name) = 0U
"""
edit(a, """                            if: """ + TEST + """
                                LowerOut\\text_count_to_int\\spaces(text indent)
                                if: LowerOut\\text_word_to_int\\add(text "return: @KernelLmx\\n") != 0
                                    return: 2
                                at := at + 1U
                                continue
""" + a)
# the result alone (the signature of the thunks)
a = """                            result_name := Walk\\state_name_to_ref_lmx\\c_word(state result_name)
                            if: result_name != 0 && length(result_name) != 0U
"""
edit(a, """                            if: """ + TEST + """
                                if: LowerOut\\text_word_to_int\\add(text "@KernelLmx") != 0
                                    return: 2
                                return: 0
""" + a)
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
