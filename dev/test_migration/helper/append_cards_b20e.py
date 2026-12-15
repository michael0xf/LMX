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
(G+'declsel_g01.lm3','d55ee12a857d4686ff91ae517c59317d76275a8f7fa399ce9d3de6398af1a74c',R,G+'declsel_g01.expected',F1,'A','Observed; main (sub, оригинал)','неоднозначность W/E: целая S и единственное безымянное поле подходят одному объявлению (отказ 3)','20',
 'БАЗА ЖИВА: ответ 3 = закреплённая неоднозначность (W и E подходят одному объявлению), seen 0; граф после = .expected ТОЧНО (поразговорно, run-3084). Ничего не исполняется. Перевод не требуется.'),
(G+'declsel_g02.lm3','d7b34f6225669c1047a488722b66aa7d357ff364c8ab7bb3d265a3543721c0e5',R,G+'declsel_g02.expected',F1,'A','Observed; main (sub, оригинал)','раскрытие по аргументам: два объявления g, раскрытые поля дают неоднозначность (норма отказ)','20',
 'БАЗА ЖИВА: ответ 3 = норма отказ (раскрытие нашло бы g(a, required b) — неоднозначность), seen 0; граф после = .expected ТОЧНО (run-3084). Перевод не требуется.'),
(G+'declsel_g03.lm3','9c3db318cdb43ddc574061d6de45bd6bdba40a1abbb8d425a4f4d6cbd6fd6315',R,G+'declsel_g03.expected',F1,'A','Observed; main (sub, оригинал)','раскрытие: три поля — сигнатуры из трёх нет, S передаётся как есть, length 3','20',
 'БАЗА ЖИВА (выход 0, run-3084): seen 3 = .expected ТОЧНО; граф после = .expected ТОЧНО (поразговорно). Попытка раскрытия не находит сигнатуру из трёх — S взята как есть. Перевод не требуется.'),
(G+'declsel_g04.lm3','997c6002f6f24f4a20291f75c05216f526eea59590d3a09624197398199500cd',R,G+'declsel_g04.expected',F1,'B','(попытки в drafts/) Observed; FArea; main_case (M; Inner; S; main)','неоднозначность W/E: S целая к @: v M и поле v к @: v (отказ 3)','20',
 'БАЗА: построение отвечает 5 (run-3084, прежняя сигнатура sub main (M(); Inner(); S(@: v Inner))). Попытки (правило 48): области в корне (run-3085) и в DATA main_case как в point_fields (run-3086) — обе строятся, прогон отвечает 5: допуск S к формалу @: v M отказывает. Закреплённый ответ 3 (неоднозначность W/E, seen 0) не воспроизведён — маршрут отказывает в допуске до выбора. Тексты в drafts/ (.rule48, .rule48b).'),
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
emptybatch = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) == 10 and r.split(chr(9))[8] == '']
print('empty batch col:', emptybatch if emptybatch else 'NONE')
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
