import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()  # fresh from disk
if not b.endswith(NL.encode('utf-8')):
    b += NL.encode('utf-8')
    io.open('cards.tsv','wb').write(b)
rows = b.decode('utf-8').split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
new_cards = []
def card(path, sha, exp, cls, areas, q, batch, note):
    new_cards.append((path, sha, R, exp, F1, cls, areas, q, note))
card(G+'declsel_b06.lm3','хеш_b06',G+'declsel_b06.expected','A','Observed; GArea; MainArea','','20',
 'Негативный воспроизведён: БАЗА 5 = черновик 5 (run-3069) — именованный мимо позиции + позиционный: нет формала для позиционного. КОНТРОЛЬ (-55): .control — оба именованные на своих местах (b := 2; a := 5): exit 0, seen 25 (run-3070). Witness — отказ допуска, не выбор объявлений. Хэш в письме-исправлении.')
card(G+'declsel_b07.lm3','хеш_b07',G+'declarg_a01.expected' if False else G+'declsel_b07.expected','A','Observed; GArea; MainArea','','20',
 'Негативный воспроизведён: БАЗА 4 = черновик 4 (run-3071) — объявление среди аргументов занимает свою позицию (Р158), отказ до вычислений. Witness — допуск объявления, не выбор. Хэш в письме-исправлении.')
card(G+'declsel_b08.lm3','хеш_b08',G+'declsel_b08.expected','A','Observed; GArea; MainArea','','20',
 'Негативный воспроизведён: БАЗА 4 = черновик 4 (run-3071) — объявление среди аргументов один занимает первую позицию; отказ 4. Хэш в письме-исправлении.')
card(G+'declsel_b10.lm3','хеш_b10',G+'declsel_b10.expected','B','(пример в drafts/) Observed; Self; MainArea; F','правило 30/32 (fncall(F) — раскрытие)','20',
 'ПОПЫТКА: перевод в drafts/. БАЗА: 0 (живая); черновик (run-3074): 5 — расхождение. Причина: fncall(F) — раскрытие вызова из Structure (правило 30/32; вопрос автора #callable-is-structure). Witness — раскрытие fncall, сохранено как написано.')
card(G+'declsel_b11.lm3','хеш_b11',G+'declsel_b11.expected','B','(история, без переписывания) Observed; HArea','правило 29/45 (история: выбор между двумя объявлениями)','20',
 'ИСТОРИЯ по -61: Witness — «required formal separates the two declarations: a call selects the one without required» — ВЫБОР между двумя объявлениями одного имени; правило 29 — затеняет последнее. Без переписывания (прежний текст остаётся свидетельством прежнего мира).')
card(G+'declsel_b12.lm3','хеш_b12',G+'declsel_b12.expected','B','(история, без переписывания) Observed; HArea','правило 29/45 (история: выбор между двумя объявлениями)','20',
 'ИСТОРИЯ по -61: Witness — «a call with two values selects the one with the required formal» — тот же выбор; правило 29 — затенение. Без переписывания.')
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
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
print('control bytes:', bad if bad else 'NONE')
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
print('rows cols != 10:', badcols if badcols else 'NONE')
print('ends NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
