import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk per -48
if not b.endswith(NL.encode('utf-8')):
    b += NL.encode('utf-8')
rows = b.decode('utf-8').split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
new_cards = [
(G+'declsel_b01.lm3','874aa5750a822fbd8e764c0277487d01f9ff477814d0c5874ffa8274a8dcbfdd',R,G+'declsel_b01.expected',F1,'A','Observed; FArea; FArea; MainArea','','20',
 'БАЗА ЖИВА (выход 0). Перевод (run-2446) --exit 0 PASS: seen 34 = .expected ТОЧНО. Два объявления f — области с одним именем FArea/FArea: вторая затеняет первую (правило 29); видимая пара — два формала, вызов f(3; 4) — совпадает с прежним выбором по числу аргументов. Значение по всем записям (-50).'),
(G+'declsel_b03.lm3','bbbb5da161a9c7362bcf8e45c813fa88e4e3a0b9e8185bb8a0b0585d8c63098d',R,G+'declsel_b03.expected',F1,'A','Observed; TwiceArea; MainArea','','20',
 'БАЗА ЖИВА (выход 0). Перевод (run-2446) --exit 0 PASS: seen 42 = .expected (twice(21) = 42). const: int: a 1 — формал под модификатором принимает данное значение (правило 46; правило 3 — первым).'),
(G+'declsel_b04.lm3','62d5b815dc85a4aca5dc3851ee08a047db2fbefea54e99ac2cd7651276a0ad6e',R,G+'declsel_b04.expected',F1,'A','Observed; GArea; MainArea','','20',
 'БАЗА ЖИВА (выход 0). Перевод (run-2446) --exit 0 PASS: seen 34 = .expected (два формала под одним модификатором — два формала; const: на первом).'),
(G+'declsel_b05.lm3','d5141c163efd1d73c08139469c3c3588f02a03f6e523fbd42d4cb7c40518501a',R,G+'declsel_b05.expected',F1,'A','Observed; GArea; MainArea','','20',
 'БАЗА ЖИВА (выход 0). Перевод (run-2446) --exit 0 PASS: seen 25 = .expected (b := 2 на своей позиции считается позиционным; a 5 по умолчанию).'),
(G+'declsel_b09.lm3','638cdca32c29c65450cb2cd2bf4d6341077dd4d06838508a70c8cda5257b173c',R,G+'declsel_b09.expected',F1,'A','Observed; FArea; MainArea','','20',
 'БАЗА ЖИВА (выход 0). Перевод (run-2446) --exit 0 PASS: seen 7 = .expected (всякий вход необязателен: f(7) без второго — не отказ).'),
]
count = 0
paths_now = set()
for r in rows:
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#') and p[0] != 'path':
        paths_now.add(p[0])
for c in new_cards:
    if c[0] not in paths_now:
        rows.append(chr(9).join(c))
        count += 1
text = NL.join(rows)
if not text.endswith(NL):
    text += NL
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(text)
print('appended', count)
# guards per -48/-60
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
print('rows cols != 10:', badcols if badcols else 'NONE')
print('ends with NL:', b2.endswith(NL))
import collections
c19 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c19))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
