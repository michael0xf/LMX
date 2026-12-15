# The byte-exact Z3c news controls (helper, 5 Dec 2026): П12 newline order, CRLF at the
# fence ends, empty body, first body line CRLF in an LF file. Real CR bytes; LF file base.
import io

D = r'dev/pointer_forms/helper/p2911/strings2-cases/'
NL = chr(10)
CR = chr(13)
BS = chr(92)

HEAD = (
    '# Z3c news control (helper, 5 Dec 2026): {title}' + NL +
    '# The atom is checked by p0; the run length is recorded as-is (a place read refuses 3 on str09).' + NL +
    '(' + NL +
    '    Observed:' + NL +
    '        int: n 0' + NL +
    ')' + NL
)
MAIN = (
    'sub: main ()' + NL +
    '    @: shared node[0]' + NL +
    '    shared' + BS + 'Observed' + BS + 'n := length(v)' + NL +
    'main()' + NL
)

# 1. empty body: === NL === -- atom 7 bytes, the value 0 bytes
p1 = (
    HEAD.format(title='the empty body (=== NL ===) -- the atom 7 bytes, the value empty.') + NL +
    'v:' + NL + '===' + NL + '===' + NL + MAIN
)
io.open(D + 'str3c_empty_body.lm3', 'w', encoding='utf-8', newline='').write(p1)

# 2. CR breaks: the body lines end with a single CR (no LF) -- П12: one break of three
body_cr = 'alpha' + CR + 'beta' + CR
p2 = (
    HEAD.format(title='single CRs as the breaks (no LF) -- the atom holds CR; the value strips the breaks.') + NL +
    'v:' + NL + '===' + NL + body_cr + '===' + NL + MAIN
)
io.open(D + 'str3c_cr_breaks.lm3', 'w', encoding='utf-8', newline='').write(p2)

# 3. CRLF at the ends: the opener and closer lines end CRLF, body lines LF
p3 = (
    HEAD.format(title='CRLF at the fence lines (opener and closer), LF body -- the ends are no value data.') + NL +
    'v:' + CR + NL + '===' + CR + NL + 'hello' + NL + '===' + CR + NL + MAIN
)
io.open(D + 'str3c_crlf_ends.lm3', 'w', encoding='utf-8', newline='').write(p3)

# 4. first body line CRLF in an LF file: the first break CR+LF, the rest LF
p4 = (
    HEAD.format(title='the first body line ends CRLF in an LF file -- the mixed first break.') + NL +
    'v:' + NL + '===' + NL + 'hello' + CR + NL + 'world' + NL + '===' + NL + MAIN
)
io.open(D + 'str3c_first_crlf.lm3', 'w', encoding='utf-8', newline='').write(p4)

for n in ('str3c_empty_body', 'str3c_cr_breaks', 'str3c_crlf_ends', 'str3c_first_crlf'):
    t = io.open(D + n + '.lm3', encoding='utf-8', newline='').read()
    print(n, 'CR', t.count(CR), 'LF', t.count(NL) - t.count(CR + NL))
