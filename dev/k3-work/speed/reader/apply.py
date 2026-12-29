# speed, 29 December: the reader at start. (1) a head's sign row is found once per name address (a table of 256 pairs made with the sign list, shared by the fresh
# lists): 9 in 10 heads are no sign and walked the whole table. (2) the closer of a bracket passes a small letter at once. apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:90], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            signs :@ExpressionSign\n            sign_count :size_t\n            absent :@KernelLmx", "            signs :@ExpressionSign\n            sign_count :size_t\n            # the answers of `list_name_to_ref_sign row` already given: (name, row) pairs, 256 of them, made with the list and shared by its fresh lists\n            seen_signs :@@\n            absent :@KernelLmx")
edit("operations.lm2", "                list\\sign_count := count\n", """                list\\sign_count := count
                list\\seen_signs := (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 512U * sizeof(@) sys.alignof(@)))
                if: list\\seen_signs != 0
                    Memory\\destination_value_count\\fill(list\\seen_signs 0 512U * sizeof(@))
""")
edit("operations.lm2", """                base :@KernelLmx Operations\\list_name_to_ref_lmx\\sign(list name)
                at :size_t 0U
                while: at < list\\sign_count
                    if: list\\signs[at]\\name = base
                        return: list\\signs + at
                    at += 1U
                return: 0
""", """                base :@KernelLmx Operations\\list_name_to_ref_lmx\\sign(list name)
                seen :@@ list\\seen_signs
                slot :size_t ((((cast: (size_t) (cast: (uintptr_t) base)) >> 4) ^ ((cast: (size_t) (cast: (uintptr_t) base)) >> 12)) & 255U) * 2U
                if: seen != 0 && base != 0 && seen[slot] = (cast: (@) base)
                    return: (cast: (@ExpressionSign) seen[slot + 1U])
                found :@ExpressionSign 0
                at :size_t 0U
                while: found = 0 && at < list\\sign_count
                    if: list\\signs[at]\\name = base
                        found := list\\signs + at
                    at += 1U
                if: seen != 0 && base != 0
                    seen[slot] := (cast: (@) base)
                    seen[slot + 1U] := (cast: (@) found)
                return: found
""")
edit("reader.lm2", """                size_t: depth := 0U, j := at
                while: j < stop && Text\\value\\is_line_break(text[j]) = 0
                    # a bracket inside a quoted text or an exact name closes nothing
""", """                size_t: depth := 0U, j := at
                while: j < stop && Text\\value\\is_line_break(text[j]) = 0
                    if: text[j] >= 'a' && text[j] <= 'z'
                        j := j + 1U
                        continue
                    # a bracket inside a quoted text or an exact name closes nothing
""")
print("ok")
