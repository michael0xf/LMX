# D-107 fix: the word route counts the word by the graph (not strlen), calls the
# byte escaper with the true count, and the escaper writes code 0 as the C octal
# escape \000 (three digits, so a following digit cannot continue the octal).
# helper, 5 Dec 2026.
import io

P = r'dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2'
NL = chr(10)
Q = chr(34)
B = chr(92)

s = io.open(P, encoding='utf-8', newline='').read()

# 1. the word route: count from the word, not from strlen
old1 = (
    '    if: kind = 2' + NL +
    '        text := c.lmx_graph_word_text(g, value)' + NL +
    '        if: text = 0' + NL +
    '            return: 1' + NL +
    '        c.fprintf(f, "        l2_gv%zu: lmx_graph_word(l2_g, ", id)' + NL +
    '        lm_graph_emit_quoted(f, text)' + NL +
    '        c.fprintf(f, ", %zuU)' + B + 'n", (cast: (size_t) c.strlen(text)))' + NL
)
assert s.count(old1) == 1, ('word route not unique', s.count(old1))
new1 = (
    '    if: kind = 2' + NL +
    '        text := c.lmx_graph_word_text(g, value)' + NL +
    '        if: text = 0' + NL +
    '            return: 1' + NL +
    '        # D-107 (5 Dec 2026): a word may hold a code 0 byte (K16 value data); the count is' + NL +
    '        # the word\'s own (lmx_graph_word_text_length), never strlen -- strlen cuts the literal.' + NL +
    '        count := c.lmx_graph_word_text_length(g, value)' + NL +
    '        c.fprintf(f, "        l2_gv%zu: lmx_graph_word(l2_g, ", id)' + NL +
    '        lm_graph_emit_quoted_bytes(f, text, count, 0)' + NL +
    '        c.fprintf(f, ", %zuU)' + B + 'n", count)' + NL
)
s = s.replace(old1, new1)

# 2. the escaper body whole: code 0 branch added, the chain re-indented one level
old2 = (
    'sub: lm_graph_emit_quoted_bytes (c.FILE@: f; char@: text; size_t: count; int: single_line)' + NL +
    '    size_t: i 0U' + NL +
    '    c.fputc(34, f)' + NL +
    '    while: i < count' + NL +
    '        if: text[i] = 10' + NL +
    '            c.fputs("' + B + B + 'n' + Q + ', f)' + NL +
    '        else:' + NL +
    '            if: text[i] = 13' + NL +
    '                c.fputs("' + B + B + 'r' + Q + ', f)' + NL +
    '            else:' + NL +
    '                if: text[i] = 9' + NL +
    '                    c.fputs("' + B + B + 't' + Q + ', f)' + NL +
    '                else:' + NL +
    '                    if: text[i] = 92 || text[i] = 34' + NL +
    '                        c.fputc(92, f)' + NL +
    '                    c.fputc((cast: (int) text[i]), f)' + NL +
    '        ---' + NL +
    '        i := i + 1U' + NL +
    '    c.fputc(34, f)' + NL +
    'return' + NL
)
assert s.count(old2) == 1, ('escaper body not unique', s.count(old2))
new2 = (
    'sub: lm_graph_emit_quoted_bytes (c.FILE@: f; char@: text; size_t: count; int: single_line)' + NL +
    '    size_t: i 0U' + NL +
    '    c.fputc(34, f)' + NL +
    '    while: i < count' + NL +
    '        # D-107: a code 0 byte is value data; in the C literal it is the octal escape ' + B + '000 --' + NL +
    '        # three digits, so a digit after it cannot continue the octal.' + NL +
    '        if: text[i] = 0' + NL +
    '            c.fputs("' + B + B + '000' + Q + ', f)' + NL +
    '        else:' + NL +
    '            if: text[i] = 10' + NL +
    '                c.fputs("' + B + B + 'n' + Q + ', f)' + NL +
    '            else:' + NL +
    '                if: text[i] = 13' + NL +
    '                    c.fputs("' + B + B + 'r' + Q + ', f)' + NL +
    '                else:' + NL +
    '                    if: text[i] = 9' + NL +
    '                        c.fputs("' + B + B + 't' + Q + ', f)' + NL +
    '                    else:' + NL +
    '                        if: text[i] = 92 || text[i] = 34' + NL +
    '                            c.fputc(92, f)' + NL +
    '                        c.fputc((cast: (int) text[i]), f)' + NL +
    '        ---' + NL +
    '        i := i + 1U' + NL +
    '    c.fputc(34, f)' + NL +
    'return' + NL
)
s = s.replace(old2, new2)
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('D-107 edit ok')
