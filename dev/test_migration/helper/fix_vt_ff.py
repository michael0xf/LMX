import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()
offs = {'VT(11)': [], 'FF(12)': []}
for i, byte in enumerate(b):
    if byte == 11:
        offs['VT(11)'].append(i)
    if byte == 12:
        offs['FF(12)'].append(i)
print(offs)
t = b.decode('utf-8')
t2 = t.replace(chr(11), chr(92) + 'v').replace(chr(12), chr(92) + 'f')
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(t2)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
print('bytes after fix:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
for i, r in enumerate(b2.decode('utf-8').split(NL)):
    if 'head_methods' in r and len(r.split(chr(9))) == 10:
        print('methods question:', r.split(chr(9))[7][:80])
print('cards.tsv', hashlib.sha256(b2).hexdigest())
