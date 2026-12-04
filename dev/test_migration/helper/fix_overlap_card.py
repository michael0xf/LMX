import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk
rows = b.decode('utf-8').split(NL)
B = chr(92)
out = []
fixed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[0].endswith('declaration_site_overlap.lm3'):
        if p[5] != 'B':
            p[5] = 'B'
            p[6] = '(история, в drafts/) Observed; DeclarationArea; BareArea'
            p[7] = 'правило 45/29 (история: прежний отказ на повтор x)'
            note = ('ИСТОРИЯ по -56: прежний отказ 3 — отказ на ПОВТОР x (формал и int: x 100, комментарий строки); '
                    'правила 29/45 — новое затеняет старое. Мой контроль убирал две причины сразу (дубликат и чтение '
                    'declaration' + B + 'data' + B + 'x — стена частей fn давала 3 отдельно); контроль обязан отличаться '
                    'только названной причиной, вторая правка — отдельно с обоснованием независимости '
                    '(как в declare_place_call). Текст в drafts/.')
            p[9] = note
            r = chr(9).join(p)
            fixed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('overlap card fixed:', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
import collections
c2 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '19')
print('batch 19:', dict(c2))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
