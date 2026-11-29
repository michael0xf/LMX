import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\register_expression_slices_examples.lm2'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
NL = chr(92) + 'n'   # the two characters: backslash, n
# lines 33..37 (1-based) hold the trace fprintf whose format string was broken
# by a real newline; rebuild it with the escaped \n.
assert 'BUFSTR' in lines[34], lines[34][:80]
lines[34] = (
    '    c.fprintf(c.stderr, "BUFSTR textlen=%zu buflen=%zu' + NL + '", '
    'c.strlen(text), len[0])'
)
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('trace fixed on line 35')
