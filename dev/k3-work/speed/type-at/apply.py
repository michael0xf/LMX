# speed, 29 December, for 233 over 232N: `@` glued behind the `]` of a square that stands on its own (a TYPE prefix: `@[]@`, `[3]@`) is the TYPE `@`, not a postfix
# dereference; behind an index square (glued to its operand, `a[i]@`) it stays postfix. The two questions of the walk for the word `var@` of such a result go out.
# apply.py KERNEL_FOLDER. NOT YET RUN.
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:90], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("reader.lm2", """                    # infix needs a left operand (grammar 3.2): after an opening bracket, a separator, a colon or at the start there is none
""", """                    # «in a TYPE position `@` is always the type» (LMX_grammar :1147): behind a square that stands on its own, not an index of an operand, the `@` is the TYPE
                    if: size = 1U && text[at] = '@' && behind != 0 && ahead = 0 && at > 0U && text[at - 1U] = ']'
                        size_t: open_at := at - 1U, depth := 0U
                        int: searching := 1
                        while: searching != 0
                            if: text[open_at] = ']'
                                depth := depth + 1U
                            if: text[open_at] = '['
                                depth := depth - 1U
                                if: depth = 0U && !(open_at > 0U && text[open_at - 1U] = ']')
                                    searching := 0
                                    continue
                            if: open_at = 0U
                                searching := 0
                                continue
                            open_at := open_at - 1U
                        if: open_at = 0U || !(Text\\value\\is_word_byte(text[open_at - 1U]) != 0 || text[open_at - 1U] = ')' || text[open_at - 1U] = '`')
                            use := 4
                    # infix needs a left operand (grammar 3.2): after an opening bracket, a separator, a colon or at the start there is none
""")
edit("walk.lm2", """                            # `@[]@`: the postfix `@` of an Array heads the cell: a pointer to an Array, written as the other Array results
                            if: named_result = 0 && Printer\\arena_place\\field(arena result_cell) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena result_name "var@") != 0
                                LowerOut\\text_count_to_int\\spaces(text indent)
                                if: LowerOut\\text_word_to_int\\add(text "@KernelLmx") != 0
                                    return: 2
                                return: 0
""", "")
edit("walk.lm2", """                            if: named_result = 0 && Printer\\arena_place\\field(arena result_cell) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena result_cell) "var@") != 0
                                array_owned := 1
""", "")
print("ok")
