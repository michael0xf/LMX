import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk
rows = b.decode('utf-8').split(NL)
out = []
seen = {}
removed = []
for r in rows:
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#'):
        if p[0] in seen:
            # keep the LATER card (newer batch supersedes); drop the earlier duplicate
            removed.append((p[0], p[8], p[5]))
            continue
        seen[p[0]] = True
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('removed earlier duplicates:', removed)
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
