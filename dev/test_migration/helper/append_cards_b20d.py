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
(G+'declsel_c09.lm3','baeac3834fb880ea5933d75f646a50a138e9a6a7868fda683555a7849d5559ad',R,G+'declsel_c09.expected',F1,'A','Observed; FooArea; BarArea; C; MainArea','запуск блока C из кода: записи блока вызывают foo и bar (S3: над фактическим родителем)','20',
 'БАЗА строится, ответ 3 на прогоне (run-3081: прежний текст, call: C в коде). Перевод (правило 48, run-3083) --exit 0 PASS: seen 11 = .expected ТОЧНО (foo +1, bar +10 — по одному разу). Запуск C() сохранён (в финальном графе call: C); записи C — вызовы по видимым именам FooArea\\foo(), BarArea\\bar(). Значения по всем записям (-50): все числа графа совпадают с .expected.'),
(G+'declsel_c09_by_name.lm3','322e43366969544832fbe38fa297daf3288a2f5b10846fb9ba257ba848427ca9',R,G+'declsel_c09_by_name.expected',F1,'A','Observed; FooArea; BarArea; D; C; MainArea','запуск блока по имени C(D) над данными D','20',
 'БАЗА: построение отвечает 5 (run-3081: прежняя сигнатура sub main (D(); C(foo(); bar()))). Перевод (правило 48, run-3083) --exit 0 PASS: seen 11 = .expected ТОЧНО. Запуск по имени C(D) сохранён (в финальном графе C: D); D — пустая область.'),
(G+'declsel_c09_data.lm3','fe1068e99b1b3e8904b3416815a6373a4216e52518c8b7c1ee50e81b57345bb0',R,G+'declsel_c09_data.expected',F1,'A','Observed; FooArea; BarArea; D; C; MainArea','запуск блока над отдельными данными call(D; C)','20',
 'БАЗА: построение отвечает 5 (run-3081). Перевод (правило 48, run-3083) --exit 0 PASS: seen 11 = .expected ТОЧНО. Форма call(D; C) сохранена как написано (в финальном графе call: D C).'),
(G+'declsel_fncall_self_measure.lm3','aad34c59ea5d18466ff2fccfb2f5bafe793ba4a9fe886d98594de7268de7cc3e',R,G+'declsel_fncall_self_measure.expected',F1,'A','Observed; Self; main (sub, оригинал)','мера: fncall(int; Self) запускает саму Structure Self, не тело','20',
 'БАЗА ЖИВА и мера воспроизведена: ответ 4 = закреплённый ответ (1 1 4, последняя цифра; run-3082 --exit 4 PASS). Граф после = .expected (seen 0, fncall int Self сохранён). Перевод не требуется: fncall(int; Self) — сама проверяемая конструкция; файл-мера, не норма автора.'),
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
print('ends with NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
