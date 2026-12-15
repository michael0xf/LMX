import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk
t = b.decode('utf-8')
rows = t.split(NL)
out = []
removed = 0
c6fixed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9:
        name = p[0].split('/')[-1]
        is_stale = (name == 'graph_call_word.lm2' and p[8] == '02' and p[5] == 'A')
        if is_stale:
            removed += 1
            continue  # drop the stale duplicate card
        if name == 'c6_effect_in_expression.lm3' and 'правило 48' not in p[9]:
            p[9] = p[9] + ' Правило 48 (-49) подтверждает: формал @: s без кандидата сохраняется той же записью.'
            r = chr(9).join(p)
            c6fixed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('removed stale:', removed, '| c6 fixed:', c6fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9, 10, 13)]
print('control bytes:', bad if bad else 'NONE')
dupes = {}
for r in b2.decode('utf-8').split(NL):
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#'):
        dupes[p[0]] = dupes.get(p[0], 0) + 1
d = {k: v for k, v in dupes.items() if v > 1}
print('duplicate paths:', d if d else 'NONE')
print('cards.tsv', hashlib.sha256(b2).hexdigest())
