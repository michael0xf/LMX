# apply4.py KERNELFOLDER -- array-count, version 4 (mac-haiku, 25 December 2026), over kernel 218 (05ae3c39d2).
# KERNELFOLDER is the folder with walk.lm2 and interpreter.lm2 of a CLEAN copy of kernel-3 at 218 (the copy is made by git archive;
# this script must not run twice on one copy). Replaces apply.py (version 3), whose refusal reached the unit's errors too late:
# the route check of the declaration (walk.lm2 about 8615, routed_into) writes the square note of the declaration's TYPE into the form
# before array_local runs, so a refusal there stayed unwritten (code 15) and was recorded a second time by the block.
# 1. The translator (walk.lm2, array_local): a flat written list whose count does not fill the written extents is refused where the declaration
#    is resolved, before the TYPE is written: every extent known (the count is their product, a zero extent gives none), or one open extent
#    (the count divides by the known product, a remainder is invalid). A note in the form is replaced by the refusal, and a refusal already recorded
#    (ruled) is kept: the first one stays first. The block (unit.lm2 about 2256) records this one once, in errors (code 11), with the declaration's name and the method.
#    A list with a row of its own is not counted here (rows_listed).
# 2. The interpreter (interpreter.lm2): at the four places where the count does not fit, a refusal with the same sentence instead of a raised
#    failure (the Array value assigned; a written list of int-like elements; a written list of Structures; a written list of a record's place).
# The templates carry no `%`: the sentence is put in for the word @SENTENCE@ (str.replace). The LMX text uses single backslashes: \\ here.
import sys, os

SENTENCE = "the Array does not take that shape: its written extents and the source's differ"


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new.replace('@SENTENCE@', SENTENCE)))


# the flag of a list with a row of its own, beside the count of the list
lay('walk.lm2', '''                listed :int 0
''', '''                listed :int 0
                rows_listed :int 0
''')

# a child that is a row (a square) marks the list as having rows; the element is counted as before
lay('walk.lm2', '''                            element_cells[elements] := (cast: (@) (square_cells + square_at))
''', '''                            if: Printer\\arena_place\\field(arena square_cells + square_at) = Printer\\field\\square
                                rows_listed := 1
                            element_cells[elements] := (cast: (@) (square_cells + square_at))
''')

# the refusal, before the declaration's TYPE is written (the count is known here: elements, the product and the open extents)
lay('walk.lm2', '''                if: listed = 0
                    if: Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0 && unknown = 0U
                        count := product
                if: chars_text != 0 && count < chars_count
''', '''                if: listed = 0
                    if: Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0 && unknown = 0U
                        count := product
                # a written list whose count does not fill its written extents is refused where the declaration is resolved, before the walk writes the declaration's TYPE:
                # every extent known (the count is their product; a zero extent gives none), or one open extent (the count divides by the known product, a remainder is invalid).
                # A list with a row of its own is no count of elements here. A note already in the form (the square of this declaration, or one tolerated by an earlier statement)
                # is replaced by this refusal; a refusal already recorded (ruled) is kept, so the first refusal stays first. The block records this one once (code 11), in the unit's errors
                if: listed != 0 && rows_listed = 0 && Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0 && ((product = 0U && elements != 0U) || (unknown = 0U && elements != product) || (unknown = 1U && product != 0U && elements % product != 0U))
                    LowerOut\\text_to_int\\release(element_text)
                    if: element_cells != 0
                        Memory\\address\\free(element_cells)
                    if: state\\ruled = 0
                        state\\form := 0
                        state\\form_sentence := 0
                        state\\wanted := name
                    return: Walk\\state_rule_to_int\\refuse(state "@SENTENCE@")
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
print('array-count version 4 laid')
