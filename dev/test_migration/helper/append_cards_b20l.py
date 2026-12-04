import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read().decode('utf-8')
rows = b.split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
P = '12345678'
new_cards = [
(G+'marks_immutable_code.lm3','c2189a2afc3333c9b958565a84666ffc71dfbbddb4ffa5eee7d2f90e415f10e6',R,G+'marks_immutable_code.expected',F1,'A','Observed; main_case','пять форм immutable на объявлениях кода','20',
 'БАЗА ЖИВА (run-3132): выход 0, граф после = .expected ТОЧНО. Перевод (правило 48, формы immutable в DATA main_case, run-3134): выход 0, seen '+P+' = pin ТОЧНО.'),
(G+'marks_immutable_data.lm3','ba0117ed5d1ca7f7ec0b68a20af2e8003f69500cfad4f15f0041551f12372a35',R,G+'marks_immutable_data.expected',F1,'A','Observed; main_case','пять форм immutable на объявлениях данных main','20',
 'БАЗА ЖИВА (run-3132): выход 0, граф после = .expected ТОЧНО. Перевод (run-3134): выход 0, seen '+P+' = pin ТОЧНО.'),
(G+'marks_immutable_supplied.lm3','79f2a99e6820321d34ea848808c0a38468748a437504db41c931f55ac8a2940a',R,G+'marks_immutable_supplied.expected',F1,'A','Observed; Data (immutable-поля; Code); main_case','immutable-поля в Data; запуск по пути Data\\Code()','20',
 'БАЗА: прогон 3 (run-3132). Перевод (правило 48; Data — область, путь-запуск Data\\Code() сохранён, run-3134): выход 0, seen '+P+' = pin ТОЧНО.'),
(G+'marks_independent_code.lm3','761663f7980800376198d2a40411edeedbc01b3c592f282caed05382373e75c5',R,G+'marks_independent_code.expected',F1,'A','Observed; main_case','пять форм independent на объявлениях кода','20',
 'БАЗА ЖИВА (run-3132): выход 0, граф после = .expected ТОЧНО. Перевод (run-3134): выход 0, seen '+P+' = pin ТОЧНО.'),
(G+'marks_independent_data.lm3','064cb1f7a86a0a38011781f1e99a02709588d403fbcdd17a6fe04ca0e7b51c02',R,G+'marks_independent_data.expected',F1,'A','Observed; main_case','пять форм independent на объявлениях данных main','20',
 'БАЗА ЖИВА (run-3132): выход 0, граф после = .expected ТОЧНО. Перевод (run-3134): выход 0, seen '+P+' = pin ТОЧНО.'),
(G+'marks_independent_supplied.lm3','58ce099666e35e4709938db12ebf75180b6db9b152189c589b29908a78feccc2',R,G+'marks_independent_supplied.expected',F1,'A','Observed; Data (independent-поля; Code); main_case','independent-поля в Data; запуск по пути Data\\Code()','20',
 'БАЗА: прогон 3 (run-3132). Перевод (правило 48; путь-запуск Data\\Code() сохранён, run-3134): выход 0, seen '+P+' = pin ТОЧНО.'),
(G+'marks_private_supplied.lm3','f0f8729dd6e2940f10d38327dcd00002106c7921eb6f54545b5e18f63533ebba',R,G+'marks_private_supplied.expected',F1,'B','(история, правило 20; private — предмет)','private-поля в Data; запуск по пути Data\\Code()','20',
 'ИСТОРИЯ по правилу 20/-67: предмет — private (снятый ресивер, правило 13 #private-binding); новый текст private содержать не может. БАЗА: прогон 3 (run-3139). Файл убран из batches; перевод не делается (история).'),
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
fixed = 0
out = []
for r in rows:
    p = r.split(chr(9))
    if len(p) == 10 and p[0] == G+'marks_chain_code.lm3':
        p[9] = ('БАЗА ЖИВА (run-3127): выход 0, граф после = .expected ТОЧНО (цепи с private). Перевод (-67: private снят — '
                'правило 13/20, снятый ресивер; остальная цепь пометок — предмет: const: immutable:; const: independent:; '
                'immutable: independent: const:, цепи из трёх и двух сохранены; run-3140): выход 0, seen 123 = pin ТОЧНО. '
                'Файл в batches — версия без private.')
        r = chr(9).join(p); fixed += 1
    elif len(p) == 10 and p[0] == G+'marks_chain_data.lm3':
        p[9] = ('БАЗА ЖИВА (run-3127): выход 0, граф = .expected ТОЧНО. Перевод (-67: private снят, цепь — предмет; run-3140): '
                'выход 0, seen 123 = pin ТОЧНО. Файл в batches — версия без private.')
        r = chr(9).join(p); fixed += 1
    elif len(p) == 10 and p[0] == G+'marks_private_code.lm3':
        p[5] = 'B'
        p[6] = '(история, правило 20; private — предмет) Observed; main_case'
        p[7] = 'пять форм private на объявлениях кода (private — предмет)'
        p[9] = ('ИСТОРИЯ по правилу 20/-67: предмет — private (снятый ресивер, правило 13 #private-binding); новый текст '
                'private содержать не может, даже если принятый интерпретатор ещё отвечает прежними значениями. База жива '
                '(run-3127, граф exact). Файл убран из batches; перевод не делается (история).')
        r = chr(9).join(p); fixed += 1
    elif len(p) == 10 and p[0] == G+'marks_private_data.lm3':
        p[5] = 'B'
        p[6] = '(история, правило 20; private — предмет) Observed; main_case'
        p[7] = 'пять форм private на объявлениях данных main (private — предмет)'
        p[9] = ('ИСТОРИЯ по правилу 20/-67: предмет — private. База жива (run-3130). Файл убран из batches; перевод '
                'не делается (история).')
        r = chr(9).join(p); fixed += 1
    out.append(r)
text = NL.join(out)
if not text.endswith(NL):
    text += NL
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(text)
print('appended', count, '| fixed', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
emptybatch = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) == 10 and r.split(chr(9))[8] == '']
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| empty batch:', emptybatch if emptybatch else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
