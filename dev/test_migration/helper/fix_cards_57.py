import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk
rows = b.decode('utf-8').split(NL)
B = chr(92)
out = []
fixed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '19':
        name = p[0].split('/')[-1]
        if name == 'declarg_a07c_form_after_off_position.lm3':
            p[5] = 'B'
            p[6] = '(пример в drafts/, .rule48retry) Observed; ProducerArea; HArea'
            p[7] = 'A07: именованный мимо позиции + форма; контроль не построен'
            p[9] = ('Класс B по -55/-57: отказ 5 = черновику 5 (run-2197), но КОНТРОЛЬ НЕ ПОСТРОЕН — две попытки: '
                    '(1) смещение убрано (форма первая, y := 4 вторая) — отказ 4, seen 0 (run-2230); '
                    '(2) семья a03c не контроль этой строки (sonnet, -57). Без проходящего контроля — B с кодом 5. '
                    'Текст и контроль-попытка в drafts/.')
            r = chr(9).join(p)
            fixed += 1
        elif name == 'declarg_a08_both_named_reversed.lm3':
            p[9] = p[9].replace('БАЗА: 0 (не исполняется).', 'БАЗА: прежний текст проходит с 0 (проверено sonnet, -57).')
            r = chr(9).join(p)
            fixed += 1
        elif name == 'declarg_a16_ordinary_call_stays_call.lm3':
            p[9] = p[9].replace('БАЗА: 0 (не исполняется).', 'БАЗА: прежний текст проходит с 0 (проверено sonnet, -57).')
            r = chr(9).join(p)
            fixed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('fixed', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
import collections
c2 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '19')
print('batch 19:', dict(c2))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
