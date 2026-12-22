"""The absent operand is a skipped position (LMX_semantics :630-637, the lead 22 December); the conditional's refusals stand at the sign that lacks its part (TERNARY_AND_SLICES :43) and say which."""
import io, re
K = 'dev/k3-work/fifth/kernel-3/kernel/'


def load(n):
    return io.open(K + n + '.lm2', encoding='utf-8', newline='').read()


def save(n, s):
    io.open(K + n + '.lm2', 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b):
    if s.count(a) != 1:
        raise SystemExit('%d of %r' % (s.count(a), a[:100]))
    return s.replace(a, b)


s = load('layout')
s = rep(s, """        dot :@KernelLmx, depth :@KernelLmx, wrapped :@KernelLmx
""", """        dot :@KernelLmx, depth :@KernelLmx, wrapped :@KernelLmx
        # where the question marks that wait for their colon stand, the last on top, and where the last colon that parted a conditional stands: a refusal points there
        asks :@size_t, ask_count :size_t, ask_room :size_t, part :size_t
""")
save('layout', s)

s = load('operations')
s = rep(s, """            list\\wrapped := 0
""", """            list\\wrapped := 0
            list\\asks := 0
            list\\ask_count := 0U
            list\\ask_room := 0U
            list\\part := 0U
""")
s = rep(s, """        colon:
            above :@KernelLmx list\\waiting
""", """        colon:
            # a colon where the arm after the colon of a conditional is still empty: that arm is absent
            if: list\\waiting != 0
                if: Operations\\list_node_to_int\\usage(list list\\waiting) = 4 && list\\slot = 2U && Operations\\list_node_index_to_int\\empty(list list\\waiting 2U) != 0
                    return: 4
            above :@KernelLmx list\\waiting
""")
s = rep(s, """        # a sign between two operands: the last operand is what it reached by the climb""", """        # a sign of two operands with nothing on its left, spaced from what follows: the operation with its left position skipped, waiting for the right one
        # (LMX_semantics :630-637: an operation that lacks an operand is a valid graph, the error belongs to the numeric use)
        lone:
            row :@ExpressionSign Operations\\list_name_to_ref_sign\\row(list name)
            if: row = 0 || (row\\uses & Operand\\uses\\infix) = 0
                return: 7
            if: list\\waiting = 0 && list\\last != 0
                outcome :int Operations\\list_to_int\\unfinished(list)
                if: outcome != 0
                    return: outcome
            made :@KernelLmx Operations\\list_name_count_to_ref_lmx\\make(list name 2U)
            if: made = 0
                return: -1
            outer :@KernelLmx list\\waiting
            if: Operations\\list_item_to_int\\place(list (cast: (@) made)) != 0
                return: -1
            made\\parent := outer
            list\\last := 0
            list\\waiting := made
            list\\slot := 1U
            return: Operations\\list_node_to_int\\modified(list made)
        # a sign between two operands: the last operand is what it reached by the climb""")
save('operations', s)

s = load('reader')
# every refusal of the rules of the operations goes through one place, which says which
sites = re.findall(r'Reader\\state_code_at_message\\refuse\(state 200 \+ outcome ([^ ]+) "an expression that the rules of the operations refuse"\)', s)
lines = s.split('\n')
for i, line in enumerate(lines):
    m = re.search(r'Reader\\state_code_at_message\\refuse\(state 200 \+ outcome ([^ ]+) "an expression that the rules of the operations refuse"\)', line)
    if not m:
        continue
    at = m.group(1)
    # the operations the outcome came from: the nearest line above that asked them
    for j in range(i - 1, max(0, i - 40), -1):
        n = re.search(r'Operations\\list_[a-z_]+\\[a-z]+\((list\\ops|state\\open\\ops|below\\ops|ops)\b', lines[j])
        if n:
            ops = n.group(1)
            break
    else:
        raise SystemExit('no operations for line %d' % i)
    lines[i] = line[:m.start()] + 'Reader\\state_ops_to_int\\refused(state %s outcome %s)' % (ops, at) + line[m.end():]
    print('site', i + 1, ops, at)
s = '\n'.join(lines)
# the bracket or line closes with an operation that waits: its empty position stays
a = s.index("            # the rule of a binary sign (two operands): an operation that waits for its operand when its bracket or line closes is refused")
b = s.index("            outcome :int Operations\\list_to_int\\close(ops)", a)
s = s[:a] + """            # an operation that lacks an operand when its bracket or line closes keeps the empty position (LMX_semantics :630-637); what a conditional lacks is refused by close
""" + s[b:]
# the question mark and its colon are noted where they stand
s = rep(s, """                if: text[at] = '?'
                    outcome := Operations\\list_to_int\\question(ops)
                else:
                    outcome := Operations\\list_to_int\\colon(ops)
                    # in a Square a colon that closes no question mark parts a slice: not written yet
                    if: outcome = 5 && state\\open\\kind = Reader\\kind\\bracket && state\\open\\closer = ']'
                        return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a slice colon")
""", """                if: text[at] = '?'
                    outcome := Operations\\list_to_int\\question(ops)
                    if: outcome = 0 && Reader\\state_ops_at_to_int\\asked(state ops at) != 0
                        return: 1
                else:
                    outcome := Operations\\list_to_int\\colon(ops)
                    if: outcome = 0
                        Reader\\state_ops_at_to_int\\parted(state ops at)
                    # a colon that closes no question mark is the separator, an atom, in a free square and where nothing stands on its left that it could head: after a
                    # closer or a number (LMX_grammar 5.2 and 5.5)
                    if: outcome = 5 && ((state\\open\\kind = Reader\\kind\\bracket && state\\open\\closer = ']') || Reader\\state_at_to_int\\headless_colon(state at) != 0)
                        state\\at := past
                        return: Reader\\state_at_past_to_int\\word(state at past)
""")
s = rep(s, """                if: behind != 0 || ahead != 0
                    return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a question mark or a colon glued to what is next to it")
""", """                if: behind != 0 || ahead != 0
                    if: text[at] = '?' || ops\\ask_count != 0U
                        return: Reader\\state_code_at_message\\refuse(state 207 at "a question mark needs its own colon, both spaced")
                    return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a question mark or a colon glued to what is next to it")
""")
# a sign of two operands with nothing on its left
s = rep(s, """                if: behind = 0 && ahead = 0 && Reader\\text_index_stop_to_int\\left_operand(text at stop) != 0
                    use := 3
""", """                if: behind = 0 && ahead = 0
                    if: Reader\\text_index_stop_to_int\\left_operand(text at stop) != 0 && ops\\last != 0 && ops\\waiting = 0
                        use := 3
                    else:
                        # with nothing on its left it is the operation with that position skipped, where something follows it on its line
                        if: Reader\\state_at_to_int\\followed(state past) != 0
                            use := 4
""")
s = rep(s, """                if: use = 3
                    outcome := Operations\\list_name_to_int\\infix(ops name)
""", """                if: use = 3
                    outcome := Operations\\list_name_to_int\\infix(ops name)
                if: use = 4
                    outcome := Operations\\list_name_to_int\\lone(ops name)
""")
s = rep(s, """        modified:
            text :@char state\\text""", """        headless_colon:
            # 1 where the byte before the colon at `at`, spaces apart, closes a bracket or ends a number: nothing there can be headed
            k :size_t at
            while: k > 0U && Text\\value\\is_horizontal_space(state\\text[k - 1U]) != 0
                k := k - 1U
            if: k = 0U
                return: 0
            before :char state\\text[k - 1U]
            if: before = ')' || before = ']'
                return: 1
            from :size_t k
            while: from > 0U && Text\\value\\is_word_byte(state\\text[from - 1U]) != 0
                from := from - 1U
            return: (cast: (int) (from < k && Text\\value\\is_decimal_digit(state\\text[from]) != 0))
        followed:
            # 1 where a field stands on the line after `at`: not the line's end, a closer, a separator or a comment
            text :@char state\\text
            k :size_t at
            while: k < state\\end && Text\\value\\is_horizontal_space(text[k]) != 0
                k := k + 1U
            if: k >= state\\end || Text\\value\\is_line_break(text[k]) != 0
                return: 0
            return: (cast: (int) (text[k] != ')' && text[k] != ']' && text[k] != '}' && text[k] != ',' && text[k] != ';' && text[k] != '#'))
        modified:
            text :@char state\\text""")
a = s.index("    state_line_end_to_size_t:\n")
s = s[:a] + """    state_ops_at_to_int:
        state :@ReadState
        ops :@OperationList
        at :size_t
        return: int
        # a question mark that waits is noted where it stands; 0, or 1 where the reading is refused for memory
        asked:
            if: ops\\ask_count = ops\\ask_room
                wider :size_t 2U * ops\\ask_room + 8U
                grown :@size_t (cast: (@size_t) Arena\\arena_count_alignment\\allocate(state\\scratch wider * sizeof(size_t) sys.alignof(size_t)))
                if: grown = 0
                    return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                if: ops\\ask_count != 0U
                    Memory\\destination_source_count\\copy(grown ops\\asks ops\\ask_count * sizeof(size_t))
                ops\\asks := grown
                ops\\ask_room := wider
            ops\\asks[ops\\ask_count] := at
            ops\\ask_count := ops\\ask_count + 1U
            return: 0
        # its colon came: the question mark waits no more, and the colon is noted
        parted:
            if: ops\\ask_count != 0U
                ops\\ask_count := ops\\ask_count - 1U
            ops\\part := at
            return: 0
    ---
    state_ops_to_int:
        state :@ReadState
        ops :@OperationList
        outcome :int
        at :size_t
        return: int
        # an expression the rules of the operations refuse, the code 200 and the outcome: at the sign that lacks its part, in words that say which
        refused:
            where :size_t at
            words :@char "an expression that the rules of the operations refuse"
            if: outcome = 1
                words := "a question mark without its colon"
                if: ops != 0 && ops\\ask_count != 0U
                    where := ops\\asks[ops\\ask_count - 1U]
            if: outcome = 2
                words := "a question mark with no condition before it"
            if: outcome = 3
                words := "the first branch of a conditional is absent"
            if: outcome = 4
                words := "the second branch of a conditional is absent"
                if: ops != 0 && ops\\part != 0U
                    where := ops\\part
            if: outcome = 5
                words := "a colon with no question mark before it"
            return: Reader\\state_code_at_message\\refuse(state 200 + outcome where words)
    ---
""" + s[a:]
s = rep(s, "                    # a colon that closes no question mark is the separator, an atom, in a free square and where nothing stands on its left that it could head: after a\n                    # closer or a number (LMX_grammar 5.2 and 5.5)\n                    if: outcome = 5 && ((state\\open\\kind = Reader\\kind\\bracket && state\\open\\closer = ']') || Reader\\state_at_to_int\\headless_colon(state at) != 0)\n", "                    # in a free square a colon that closes no question mark is the separator, an atom (LMX_grammar 5.2)\n                    if: outcome = 5 && state\\open\\kind = Reader\\kind\\bracket && state\\open\\closer = ']'\n")
s = rep(s, "        headless_colon:\n            # 1 where the byte before the colon at `at`, spaces apart, closes a bracket or ends a number: nothing there can be headed\n            k :size_t at\n            while: k > 0U && Text\\value\\is_horizontal_space(state\\text[k - 1U]) != 0\n                k := k - 1U\n            if: k = 0U\n                return: 0\n            before :char state\\text[k - 1U]\n            if: before = ')' || before = ']'\n                return: 1\n            from :size_t k\n            while: from > 0U && Text\\value\\is_word_byte(state\\text[from - 1U]) != 0\n                from := from - 1U\n            return: (cast: (int) (from < k && Text\\value\\is_decimal_digit(state\\text[from]) != 0))\n", '')
s = rep(s, '                outcome := Operations\\list_to_int\\colon(ops)\n                if: outcome = 0\n                    state\\open\\mark := 1\n                    state\\at := past\n                    return: 0\n', '                outcome := Operations\\list_to_int\\colon(ops)\n                if: outcome = 0\n                    Reader\\state_ops_at_to_int\\parted(state ops at)\n                    state\\open\\mark := 1\n                    state\\at := past\n                    return: 0\n')
save('reader', s)
