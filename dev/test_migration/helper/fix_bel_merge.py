import io, hashlib
NL = chr(10)
BS = chr(92)
b = open('cards.tsv','rb').read()
bad = [i for i, byte in enumerate(b) if byte < 32 and byte not in (9, 10, 13)]
print('bad byte offsets:', bad)
t = b.decode('utf-8')
# BEL came from '\a' intended as backslash-a in the merge_repeat question
t2 = t.replace(chr(7), BS + 'a')
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(t2)
b2 = open('cards.tsv','rb').read()
bad2 = [byte for byte in set(b2) if byte < 32 and byte not in (9, 10, 13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
print('bytes after fix:', bad2 if bad2 else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
for i, r in enumerate(b2.decode('utf-8').split(NL)):
    if BS + 'a' in r and 'merge_repeat' in r:
        print('fixed row question:', r.split(chr(9))[7])
print('cards.tsv', hashlib.sha256(b2).hexdigest())
