# apply.py KERNELFOLDER -- array-count (mac-haiku, 25 December 2026), over kernel 217 (9685b27632); KERNELFOLDER is the folder with walk.lm2 and interpreter.lm2.
# NOT PROVEN yet: the generations, the tests and the neighbours are checked by the steps in README.md.
# The templates carry no `%`: the sentence is put in for the word @SENTENCE@ (str.replace), so that the LMX text is written as it is.
# One sentence for every refusal of a list whose count does not fill the written extents: the sentence the translator already gives an assignment
# (walk.lm2, the assignment of an Array), so that the translator and the interpreter answer one program with one sentence.
# 1. The translator (walk.lm2, the declaration of an Array with a written list): a list whose count does not fill the written extents is refused where the declaration
#    is resolved (code 11): every extent known, the count is their product; one open extent, the count divides by the known ones (a remainder is invalid).
#    The refusal is recorded at once in the unit's errors (Unit\state_to_int\refuse), with the place (state\wanted) and the method, as the other refusals are.
# 2. The interpreter (interpreter.lm2): at the four places where the count does not fit, a refusal with the same sentence instead of a raised failure
#    (the Array value assigned; a written list of int-like elements; a written list of Structures; a written list of a record's place).
import sys, os

SENTENCE = "the Array does not take that shape: its written extents and the source's differ"


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new.replace('@SENTENCE@', SENTENCE)))


lay('walk.lm2', '''                if: listed = 0
                    if: Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0 && unknown = 0U
                        count := product
                if: chars_text != 0 && count < chars_count
''', '''                if: listed = 0
                    if: Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0 && unknown = 0U
                        count := product
                # a written list whose count does not fill the written extents is refused where the declaration is resolved: every extent known (the count is their product),
                # or one open extent (the count divides by the known product, a remainder is invalid). The refusal is recorded at once in the unit's errors, with the place
                # and the method, so that a later pass of the program, which resets the form of the walk, does not replace it with a note
                if: listed != 0 && Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0 && ((unknown = 0U && elements != product) || (unknown != 0U && product != 0U && elements % product != 0U))
                    LowerOut\\text_to_int\\release(element_text)
                    state\\wanted := Walk\\state_place_name_to_ref_lmx\\of(state slot)
                    refused_here :int Walk\\state_rule_to_int\\refuse(state "@SENTENCE@")
                    Unit\\state_to_int\\refuse(state)
                    return: refused_here
                if: chars_text != 0 && count < chars_count
''')

# the Array value assigned (its count is asked by the rule of lengths before the copy)
lay('interpreter.lm2', '''                if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) length((cast: (@KernelLmx) source))) = 0
                    return: Interpreter\\state_failure_to_int\\raised(state)
''', '''                if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) length((cast: (@KernelLmx) source))) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "@SENTENCE@")
''')

# a written list in a declaration of an Array of int-like elements (also the assignment of a written list)
lay('interpreter.lm2', '''                count :size_t length(holder)
                element :@KernelLmx Interpreter\\state_type_to_ref_lmx\\element(state type)
                if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) count) = 0
                    return: Interpreter\\state_failure_to_int\\raised(state)
''', '''                count :size_t length(holder)
                element :@KernelLmx Interpreter\\state_type_to_ref_lmx\\element(state type)
                if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) count) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "@SENTENCE@")
''')

# a written list in a declaration of an Array of Structures
lay('interpreter.lm2', '''                count :size_t length(holder)
                if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) count) = 0
                    return: Interpreter\\state_failure_to_int\\raised(state)
''', '''                count :size_t length(holder)
                if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) count) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "@SENTENCE@")
''')

# a written list of a record's place
lay('interpreter.lm2', '''                        if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) length(written_array)) = 0
                            return: Interpreter\\state_failure_to_int\\raised(state)
''', '''                        if: Arrays\\array_shape_count_to_int\\takes(arena Interpreter\\state_type_to_ref_lmx\\shape(state type) length(written_array)) = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "@SENTENCE@")
''')
print('array-count laid')
