# D-106 fix: lm_graph_emit_quoted_bytes escapes LF/CR/TAB unconditionally.
# The transport escapes are C escapes; the generated C decodes them back to the
# raw bytes and the length argument keeps the raw count (helper, 5 Dec 2026).
import io

P = r'dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2'
Q = chr(34)
B = chr(92)
NL = chr(10)

s = io.open(P, encoding='utf-8', newline='').read()

old = (
    '# A spelling as an L1 string literal: a quote and a backslash escaped.' + NL +
    'sub: lm_graph_emit_quoted_bytes (c.FILE@: f; char@: text; size_t: count; int: single_line)' + NL +
    '    size_t: i 0U' + NL +
    '    c.fputc(34, f)' + NL +
    '    while: i < count' + NL +
    '        if: single_line != 0 && text[i] = 10' + NL +
    '            c.fputs(' + Q + B + B + 'n' + Q + ', f)' + NL +
    '        else:' + NL +
    '            if: single_line != 0 && text[i] = 13' + NL +
    '                c.fputs(' + Q + B + B + 'r' + Q + ', f)' + NL +
    '            else:' + NL +
    '                if: single_line != 0 && text[i] = 9' + NL +
    '                    c.fputs(' + Q + B + B + 't' + Q + ', f)' + NL +
    '                else:' + NL
)
assert s.count(old) == 1, ('old block not unique', s.count(old))

new = (
    '# A spelling as an L1 string literal: the transport escapes of the P0 reader -- a backslash and a quote,' + NL +
    '# and the breaks LF, CR, TAB as the C escapes (D-106, 5 Dec 2026: a raw break inside a quoted literal' + NL +
    '# refused the L1 route with parse error 19; the transport escapes are C escapes, the generated C decodes' + NL +
    '# them back to the raw bytes and the length argument keeps the raw count; the two modes now agree).' + NL +
    'sub: lm_graph_emit_quoted_bytes (c.FILE@: f; char@: text; size_t: count; int: single_line)' + NL +
    '    size_t: i 0U' + NL +
    '    c.fputc(34, f)' + NL +
    '    while: i < count' + NL +
    '        if: text[i] = 10' + NL +
    '            c.fputs(' + Q + B + B + 'n' + Q + ', f)' + NL +
    '        else:' + NL +
    '            if: text[i] = 13' + NL +
    '                c.fputs(' + Q + B + B + 'r' + Q + ', f)' + NL +
    '            else:' + NL +
    '                if: text[i] = 9' + NL +
    '                    c.fputs(' + Q + B + B + 't' + Q + ', f)' + NL +
    '                else:' + NL
)
s = s.replace(old, new)
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('edit ok: 3 conditions made unconditional, comment replaced')
