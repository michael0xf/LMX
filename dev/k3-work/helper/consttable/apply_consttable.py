#!/usr/bin/env python3
# apply_consttable.py (helper, 26 December 2026): the constant table of a system scalar TYPE, `lm_k1 :[]int [1 2 3]`, for the L1 printer of
# the kernel (kernel/l1_unit.lm2, the `tables:` of arena_methods_statics_to_ref_char). It prints under the table's mark
#   static const int lm_k1_data[3] = {1, 2, 3};
#   static KernelLmx lm_k1 = {0, 3U, (void *)lm_k1_data};
# The record form (`numbers :[]Row [[1 0] [2 0]]`) is not touched: its rows are structures, the scalar branch takes rows that are no structure.
# A row that is no number, a TYPE that C spells no scalar, a written extent `[N]` that is not the count of the values, and an empty table are
# refused by name. The piece of splice.lm2 runs from its mark to the next mark, so both lines stand under one mark: splice needs no change.
# Only kernel/l1_unit.lm2 is written, and only in the TREE given. Usage: python3 -I apply_consttable.py TREE
# The change is applied once: a tree that has it is refused.
import sys, pathlib, hashlib

TREE = pathlib.Path(sys.argv[1])
UNIT = TREE / "lmx-dev/kernel-3/kernel/l1_unit.lm2"

CALL_ANCHOR = "                        # the element TYPE and the name of a table are names of the source: each takes its platform spelling (spelled_prefix with the C99 rule off)\n"
CALL_NEW = r'''                        # a table of a scalar system TYPE: its rows are numbers, not records; its printer writes its C lines under this mark
                        if: L1Graph\slots\count(rows) > 0U
                            first_row :@@ L1Graph\slot_at\address(rows 0U)
                            probe :@KernelLmx first_row@
                            if: probe != 0 && Records\value\type_of((cast: (@byte) probe)) != Types\arena_to_ref_lmx\structure(arena)
                                if: L1Unit\arena_scalar_table_to_ref_char\scalars(arena out refused_rule refused_node declared named element rows) = 0
                                    return: 0
                                continue
'''

GROUP_ANCHOR = "        # Join the declarations and any required C providers before the prototypes and function bodies.\n"
GROUP_NEW = r'''        # The constant table of a system scalar TYPE (`lm_k1 :[]int [1 2 3]`): printed as `static const int lm_k1_data[3] = {1, 2, 3};` and
        # `static KernelLmx lm_k1 = {0, 3U, (void *)lm_k1_data};`, both under the table's mark. A row that is no number, a TYPE that C spells no
        # scalar, a written extent [N] that is not the count of the values, and an empty table are refused by name (0).
        arena_scalar_table_to_ref_char:
            arena :@KernelArena
            out :@LowerText
            refused_rule :@@char
            refused_node :@@KernelLmx
            declared :@KernelLmx
            named :@KernelLmx
            element :@KernelLmx
            rows :@KernelLmx
            return: int
            scalars:
                count :size_t L1Graph\slots\count(rows)
                if: count = 0U
                    L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node declared)
                    return: 0
                if: Types\arena_bytes_description\get(arena (cast: (@char) element\storage) length(element)) = 0
                    L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node declared)
                    return: 0
                element_c :@char L1Text\ctype\of((cast: (@char) element\storage), length(element))
                if: element_c = 0
                    L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node declared)
                    return: 0
                typed_cell :@@ L1Graph\slot_at\address(declared 1U)
                typed :@KernelLmx typed_cell@
                square :@KernelLmx 0
                if: typed != 0
                    square := L1Graph\cell_name\lookup(arena L1Graph\slot_at\address(typed 0U))
                if: square = 0 || length(square) < 2U
                    L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node declared)
                    return: 0
                sq :@char (cast: (@char) square\storage)
                written :size_t 0U
                at :size_t 1U
                while: at + 1U < length(square)
                    if: sq[at] < '0' || sq[at] > '9'
                        L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node declared)
                        return: 0
                    written := written * 10U + (cast: (size_t) (sq[at] - '0'))
                    at := at + 1U
                if: length(square) > 2U && written != count
                    L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node declared)
                    return: 0
                if: LowerOut\text_word_to_int\add(out "static const ") != 0 || LowerOut\text_word_to_int\add(out element_c) != 0 || LowerOut\text_char_to_int\put(out ' ') != 0
                    return: 0
                named_prefix :@char L1Text\words\spelled_prefix\of((cast: (@char) named\storage), length(named), 1, 0)
                if: LowerOut\text_word_to_int\add(out named_prefix) != 0 || LowerOut\text_lmx_to_int\add(out named) != 0 || LowerOut\text_word_to_int\add(out "_data[") != 0 || LowerOut\text_number_to_int\write(out count) != 0 || LowerOut\text_word_to_int\add(out "] = {") != 0
                    return: 0
                row :size_t 0U
                while: row < count
                    held :@@ L1Graph\slot_at\address(rows row)
                    value :@KernelLmx held@
                    if: row != 0U && LowerOut\text_word_to_int\add(out ", ") != 0
                        return: 0
                    if: value = 0 || Records\value\type_of((cast: (@byte) value)) = Types\arena_to_ref_lmx\characters(arena) || Records\value\type_of((cast: (@byte) value)) = Types\arena_to_ref_lmx\name(arena)
                        L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node rows)
                        return: 0
                    word :@KernelLmx 0
                    word := Names\arena_address\lookup(arena (cast: (@) value))
                    if: word = 0 || length(word) = 0U
                        L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node rows)
                        return: 0
                    first :char ((cast: (@char) word\storage))[0]
                    if: first != '-' && (first < '0' || first > '9')
                        L1Unit\arena_refused_to_ref_char\refuse(arena out refused_rule refused_node rows)
                        return: 0
                    if: LowerOut\text_lmx_to_int\add(out word) != 0
                        return: 0
                    row := row + 1U
                if: LowerOut\text_word_to_int\add(out "};\n") != 0
                    return: 0
                if: LowerOut\text_word_to_int\add(out "static KernelLmx ") != 0 || LowerOut\text_word_to_int\add(out named_prefix) != 0 || LowerOut\text_lmx_to_int\add(out named) != 0 || LowerOut\text_word_to_int\add(out " = {0, ") != 0 || LowerOut\text_number_to_int\write(out count) != 0 || LowerOut\text_word_to_int\add(out "U, (void *)") != 0 || LowerOut\text_word_to_int\add(out named_prefix) != 0 || LowerOut\text_lmx_to_int\add(out named) != 0 || LowerOut\text_word_to_int\add(out "_data};\n") != 0
                    return: 0
                return: 1
        ---
'''

MARKER = "arena_scalar_table_to_ref_char"


def main():
    raw = UNIT.read_bytes()
    nl = "\r\n" if b"\r\n" in raw else "\n"
    text = raw.decode("utf-8").replace("\r\n", "\n")
    if MARKER in text:
        sys.exit("refused: %s already has the scalar table printer" % UNIT)
    for anchor in (CALL_ANCHOR, GROUP_ANCHOR):
        assert text.count(anchor) == 1, ("anchor not unique", anchor[:70], text.count(anchor))
    text = text.replace(CALL_ANCHOR, CALL_NEW + CALL_ANCHOR)
    text = text.replace(GROUP_ANCHOR, GROUP_NEW + GROUP_ANCHOR)
    UNIT.write_bytes(text.replace("\n", nl).encode("utf-8"))
    digest = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    print("applied to", UNIT)
    print("script sha256", digest[:16])


if __name__ == "__main__":
    main()
