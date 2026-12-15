import io

P = '/tmp/dtext/src/tools/docs_text.lm2'
s = io.open(P, encoding='utf-8', newline='').read()
NL = chr(10)
old = (
'        if: point = 13U' + NL +
'            result[used] := (cast: (char) 10)' + NL +
'            used := used + 1U' + NL +
'            scan := scan + 1U' + NL +
'            if: scan < count && raw[scan] = (cast: (char) 10)' + NL +
'                scan := scan + 1U' + NL +
'            ---' + NL
)
assert s.count(old) == 1, s.count(old)
new = (
'        # K35: a line ending is CR LF or a single LF -> LF; a lone CR is content and stays' + NL +
'        # the CR byte.' + NL +
'        if: point = 13U && scan + width < count && raw[scan + width] = (cast: (char) 10)' + NL +
'            result[used] := (cast: (char) 10)' + NL +
'            used := used + 1U' + NL +
'            scan := scan + width + 1U' + NL +
'        ---' + NL
)
s = s.replace(old, new)
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('dt_text fixed in scratch')
