# speed, 27 December: a counted loop `while: j <= n` runs in pieces as `j < n` does (levenshtein's loops). A piece then takes bound - counter + 1
# turns, so the difference is cut one below the piece. apply.py KERNEL_FOLDER (over 226)
import sys
p = sys.argv[1] + "/walk.lm2"; s = open(p, encoding="utf-8", newline="").read()
def edit(a, b, count=1):
    global s
    assert s.count(a) >= 1, a[:80]
    assert count == 0 or s.count(a) == count, (a[:80], s.count(a))
    s = s.replace(a, b)
edit('if: sign = 0 || Printer\\arena_name_word\\equals(arena sign "<") = 0\n',
     'if: sign = 0 || (Printer\\arena_name_word\\equals(arena sign "<") = 0 && Printer\\arena_name_word\\equals(arena sign "<=") = 0)\n')
start = s.index("            # the head of a piece: how many turns it takes"); end = s.index("            # the end of a piece: the turns counted down", start)
head = s[start:end]
a = "                # one turn more than fits:"
assert head.count(a) == 1
line = head[head.index(a):]; pad = "                "
head = head.replace(pad + "piece :size_t (cast: (size_t) Thread\\poll\\work) / weight + 1U\n",
    pad + "piece :size_t (cast: (size_t) Thread\\poll\\work) / weight + 1U\n" +
    pad + "# `<=`: the loop takes one turn more than the difference of its sides\n" +
    pad + "over :size_t 0U\n" +
    pad + 'if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells) "<=") != 0\n' +
    pad + "    over := 1U\n")
assert head.count("LowerOut\\text_number_to_int\\write(text piece)") == 2
head = head.replace("LowerOut\\text_number_to_int\\write(text piece)", "LowerOut\\text_number_to_int\\write(text piece - over)")
a = 'LowerOut\\text_word_to_int\\add(text "lm_q")'
i = head.rindex(pad + "LowerOut\\text_count_to_int\\spaces(text indent)\n", 0, head.index(a))
head = head[:i] + (pad + "if: over != 0U\n" +
    pad + "    LowerOut\\text_count_to_int\\spaces(text indent)\n" +
    pad + '    LowerOut\\text_word_to_int\\add(text "lm_p")\n' +
    pad + "    LowerOut\\text_number_to_int\\write(text indent)\n" +
    pad + '    LowerOut\\text_word_to_int\\add(text " := lm_p")\n' +
    pad + "    LowerOut\\text_number_to_int\\write(text indent)\n" +
    pad + '    LowerOut\\text_word_to_int\\add(text " + 1U\\n")\n') + head[i:]
s = s[:start] + head + s[end:]
open(p, "w", encoding="utf-8", newline="").write(s)
print("ok")
