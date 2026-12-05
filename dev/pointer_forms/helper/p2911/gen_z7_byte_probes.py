# Z7 byte-exact probes (helper, 5 Dec 2026): П1 (spaces after the opener fence -- outside the
# value) and the CRLF body (inner breaks are value data as written; the break before the closer
# line is not). Real bytes; LF base.
import io

D = r'dev/pointer_forms/helper/p2911/strings2-cases/'
NL = chr(10)
CR = chr(13)

HEAD = (
    '# Z7 probe (helper, 5 Dec 2026): {title}' + NL +
    '(' + NL +
    '    Observed:' + NL +
    '        int: n 0' + NL +
    ')' + NL +
    'sub: main ()' + NL +
    '    @: shared node[0]' + NL
)
MAIN = 'main()' + NL

# 1. П1: three spaces after the opener fence -- the atom holds them, the value does not.
p1 = (
    HEAD.format(title='spaces after the opener fence -- outside the value (expect 5).') +
    '    shared' + chr(92) + 'Observed' + chr(92) + 'n := length(===' + '   ' + NL +
    'hello' + NL +
    '===' + NL +
    ')' + NL +
    MAIN
)
io.open(D + 'str7_block_tail.lm3', 'w', encoding='utf-8', newline='').write(p1)

# 2. CRLF body: `hello` CRLF `world` CRLF then the closer line -- inner CRLF pairs are value
# data as written; the break before the closer line is not. Expect 12 (5+2+5).
p2 = (
    HEAD.format(title='the CRLF body -- inner breaks are value data (expect 12).') +
    '    shared' + chr(92) + 'Observed' + chr(92) + 'n := length(===' + NL +
    'hello' + CR + NL +
    'world' + CR + NL +
    '===' + NL +
    ')' + NL +
    MAIN
)
io.open(D + 'str7_block_crlf.lm3', 'w', encoding='utf-8', newline='').write(p2)

for n in ('str7_block_tail', 'str7_block_crlf'):
    t = io.open(D + n + '.lm3', encoding='utf-8', newline='').read()
    print(n, 'CR', t.count(CR), 'LF', t.count(NL) - t.count(CR + NL))
