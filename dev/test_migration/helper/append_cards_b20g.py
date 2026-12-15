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
(G+'declsel_b01b.lm3','5f68589993151e4fb20cca17adfc6a0fe093b9df1cfdb93a78ed55f10957d23b',R,G+'declsel_b01b.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','две объявки B01 с разным числом формалов; вызов с одним значением подходит обеим — неоднозначность (R82)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями одного имени. БАЗА (run-3097): ответ 3 = закреплённая неоднозначность, seen 0. Переписывание по -61 не делается.'),
(G+'declsel_b02.lm3','1f5a86f31aa84e9f439e8f07d89d0f4b532c1d7352167896e992cb9fb185a8e4',R,G+'declsel_b02.expected',F1,'A','Observed; FArea; main_case (A; main)','формал без модели принимает любую Structure (пин: seen 1)','20',
 'БАЗА ЖИВА (run-3097): выход 0, граф после = .expected ТОЧНО (seen 1). Перевод (правило 48, форма batch-20, run-3098): выход 0, seen 1 = pin ТОЧНО — формал @: v без модели принимает A.'),
(G+'declsel_b10direct.lm3','3303170519c4c92538251cc9b070133c4d95e7f585ba6b299d26fbd93afe5b40',R,G+'declsel_b10direct.expected',F1,'B','(попытка в drafts/) Observed; SelfArea; main_case','fncall(Self\\return; Self\\code) — вызов своими частями: значение 7','20',
 'БАЗА ЖИВА (run-3097): выход 0, граф после = .expected ТОЧНО (seen 7). ПОПЫТКА (правило 48, fncall(SelfArea\\Self\\return; SelfArea\\Self\\code), run-3098): построение проходит, прогон отвечает 5 — вызов функции своими частями (return/code) в областной форме не исполняется. Расхождение: база 7 → черновик 5. Текст в drafts/.'),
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
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
emptybatch = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) == 10 and r.split(chr(9))[8] == '']
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| empty batch:', emptybatch if emptybatch else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
