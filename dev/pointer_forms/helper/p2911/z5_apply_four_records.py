# Z5 apply: the four block-text records (entries 548 n3, 549 n4, 550 n80, 116 string_mark_block).
# Derivation by rule (atom = opener fence + break + body with its final break + closer fence;
# MIX shifted by fence+break from the first `=`); old values byte-verified first; idempotent.
import io, json

NL = chr(10)
Q = chr(34)

EP = 'tests/parser/current/expectations.json'
d = json.load(io.open(EP, encoding='utf-8'))

HEAD = 'structure fields=1' + NL + '  frame head=' + Q + 'doc' + Q + ' body=structure fields=1' + NL + '    atom ' + Q
TAIL = Q + NL + '    Tail cutter trailer spelling=' + Q + 'end' + Q + ' fields=1' + NL + '      atom ' + Q + 'doc' + Q + NL

def make(old_body, fence, new_atom_lines):
    old_exact = HEAD + old_body + TAIL
    new_exact = HEAD + NL.join(new_atom_lines) + TAIL
    return old_exact, new_exact

cases = [
    # (entry index, name, old body, fence, new atom lines)
    (548, 'n3', 'line one' + NL + '==' + NL + '====' + NL + '=====', '===',
     ['===', 'line one', '==', '====', '=====', '===']),
    (549, 'n4', 'line one' + NL + '===' + NL + '=====' + NL + '======', '====',
     ['====', 'line one', '===', '=====', '======', '====']),
    (550, 'n80', 'line one' + NL + '=' * 79 + NL + '=' * 81 + NL + '=' * 82, '=' * 80,
     ['=' * 80, 'line one', '=' * 79, '=' * 81, '=' * 82, '=' * 80]),
]

for idx, name, old_body, fence, new_lines in cases:
    old_exact, new_exact = make(old_body, fence, new_lines)
    e = d[idx]
    assert e['path'].endswith('quotes_block_' + name + '.lmx'), (idx, e['path'])
    if e['stdout_exact'] == old_exact:
        e['stdout_exact'] = new_exact
        print(name, 'updated; atom bytes:', len(new_exact) - len(old_exact) + len(old_body.encode()) - old_body.count(NL) - old_body.count(chr(13)))
    else:
        assert e['stdout_exact'] == new_exact, (name, 'unknown state')
        print(name, 'already updated')

# string_mark_block: atom + MIX offsets
e = d[116]
assert e['path'].endswith('string_mark_block.lmxfake') is False
old_atom = '    atom ' + Q + 'alpha {m: 1} beta' + NL + '{) {z}' + Q + NL
new_atom = '    atom ' + Q + '===' + NL + 'alpha {m: 1} beta' + NL + '{) {z}' + NL + '===' + Q + NL
old_mix = '      MIX at 6 structure fields=1' + NL
new_mix = '      MIX at 10 structure fields=1' + NL
old_mix2 = '      MIX at 21 structure fields=1' + NL
new_mix2 = '      MIX at 25 structure fields=1' + NL
cur = e['stdout_exact']
if old_atom in cur:
    assert cur.count(old_atom) == 1 and cur.count(old_mix) == 1 and cur.count(old_mix2) == 1
    cur = cur.replace(old_atom, new_atom).replace(old_mix, new_mix).replace(old_mix2, new_mix2)
    e['stdout_exact'] = cur
    print('string_mark_block updated')
else:
    assert new_atom in cur and new_mix in cur and new_mix2 in cur, 'string_mark_block unknown state'
    print('string_mark_block already updated')

io.open(EP, 'w', encoding='utf-8', newline='').write(
    json.dumps(d, ensure_ascii=False, indent=2) + NL)
print('expectations.json written')

# report the new atom byte counts
for idx, name in ((548, 'n3'), (549, 'n4'), (550, 'n80'), (116, 'mark')):
    t = d[idx]['stdout_exact']
    i = t.find('atom ' + Q) + 6
    j = t.find(Q + NL, i)
    print(name, 'new atom bytes:', len(t[i:j].encode('utf-8')))
