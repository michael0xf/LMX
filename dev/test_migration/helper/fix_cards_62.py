import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk
rows = b.decode('utf-8').split(NL)
B = chr(92)
out = []
fixed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '20' and p[0].endswith('declsel_b04.lm3'):
        p[9] = ('ИСПРАВЛЕНО по -62: оба формала под ОДНИМ const (прежняя сигнатура g((const (int a 1) (int b 2))); '
                'дерево .expected — const с двумя строками). Форма вертикального блока const: / end: const в DATA области. '
                'RUN (run-2781) --exit 0 PASS: seen 34 = .expected. Тексты batch 20 перенесены в batches/20 '
                '(были в batches/19 — моя ошибка путей).')
        r = chr(9).join(p)
        fixed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('b04 card fixed:', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
print('cards.tsv', hashlib.sha256(b2).hexdigest())
