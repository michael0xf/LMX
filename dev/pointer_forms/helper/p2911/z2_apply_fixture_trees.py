# Z2 apply: entry 145 of expectations.json + the three parts_constructs .out files.
# The old values are byte-verified first; replacements keep each line's own ending
# (the .out files: CRLF everywhere except the final PARTS line, bare LF).
import io, json

NL = chr(10)
CR = chr(13)
Q = chr(34)

EP = 'tests/parser/current/expectations.json'
d = json.load(io.open(EP, encoding='utf-8'))
e = d[145]

old_exact = (
    'structure fields=2' + NL +
    '  frame head=' + Q + 'doc' + Q + ' body=structure fields=1' + NL +
    '    atom ' + Q + 'alpha' + NL + NL + '    beta' + Q + NL +
    '    Tail cutter trailer spelling=' + Q + 'end' + Q + ' fields=1' + NL +
    '      atom ' + Q + 'doc' + Q + NL +
    '  frame head=' + Q + 'x' + Q + ' body=structure fields=1' + NL +
    '    atom ' + Q + '1' + Q + NL
)
new_exact = (
    'structure fields=2' + NL +
    '  frame head=' + Q + 'doc' + Q + ' body=structure fields=1' + NL +
    '    atom ' + Q + '===' + NL + 'alpha' + NL + NL + '    beta' + NL + '===' + Q + NL +
    '    Tail cutter trailer spelling=' + Q + 'end' + Q + ' fields=1' + NL +
    '      atom ' + Q + 'doc' + Q + NL +
    '  frame head=' + Q + 'x' + Q + ' body=structure fields=1' + NL +
    '    atom ' + Q + '1' + Q + NL
)
if e['stdout_exact'] == old_exact:
    old_line = '    atom ' + Q + 'alpha' + NL + NL + '    beta' + Q + NL
    new_line = '    atom ' + Q + '===' + NL + 'alpha' + NL + NL + '    beta' + NL + '===' + Q + NL
    assert e['stdout_exact'].count(old_line) == 1
    e['stdout_exact'] = e['stdout_exact'].replace(old_line, new_line)
    io.open(EP, 'w', encoding='utf-8', newline='').write(
        json.dumps(d, ensure_ascii=False, indent=2) + NL)
    print('entry 145 updated')
else:
    assert e['stdout_exact'] == new_exact, 'entry 145 in unknown state'
    print('entry 145 already updated')

for name in ('lines', 'bytes', 'offsets'):
    p = 'tests/parser/current/parts_constructs.parts-' + name + '.out'
    t = io.open(p, encoding='utf-8', newline='').read()
    E = CR + NL
    old_atom = '    atom ' + Q + 'alpha {m: 1} beta' + E + '{) {z}' + Q + E
    new_atom = '    atom ' + Q + '===' + E + 'alpha {m: 1} beta' + E + '{) {z}' + E + '===' + Q + E
    if t.count(old_atom) == 1:
        pass
    else:
        assert t.count(new_atom) == 1, (p, 'atom in unknown state', t.count(old_atom), t.count(new_atom))
        print(name, 'already updated')
        continue
    t = t.replace(old_atom, new_atom)
    for old_mix, new_mix in (('MIX at 6 ', 'MIX at 10 '), ('MIX at 21 ', 'MIX at 25 ')):
        assert t.count(old_mix) == 1, (p, old_mix, t.count(old_mix))
        t = t.replace(old_mix, new_mix)
    assert t.count(CR + NL) > 0, (p, 'CRLF lost?')
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
    crlf = t.count(CR + NL)
    bare = t.count(NL) - crlf
    print(name, 'updated; CRLF', crlf, 'bare-LF', bare)
