import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read()
if not b.endswith(NL.encode('utf-8')):
    b += NL.encode('utf-8')
rows = b.decode('utf-8').split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
new_cards = [
(G+'marks_code_dynamic_private.lm3','b44e2d468d0525858afe351a5277f31e51456d6ed91994335f5ff6fb08665c1c',R,G+'marks_code_dynamic_private.expected',F1,'B','(история, правило 20; private — предмет) Observed; PeekArea; main_case','private прячет каждое объявление-аргумент: вызываемое не находит a и b среди имён','20',
 'ИСТОРИЯ по правилу 20/-67: предмет — private (снятый ресивер, правило 13 #private-binding). БАЗА не прогонялась отдельно: предмет непереносим. Перевод не делается (история).'),
(G+'marks_code_dynamic_public.lm3','1271e2aae7b1a62685a34a31062d575f2bdbd70a3fe352e1f0f3a8a554d009ae',R,G+'marks_code_dynamic_public.expected',F1,'A','Observed; PeekArea; main_case (a; b; main)','без private: вызываемое читает имена вызывающего как свои (пин: seen 12)','20',
 'БАЗА ЖИВА (run-3142): выход 0, граф после = .expected ТОЧНО. Перевод (правило 48: имена a/b в DATA main_case, peek читает свободные имена, run-3147): выход 0, seen 12 = pin ТОЧНО.'),
(G+'marks_code_dynamic_read.lm3','036d598af4b9a87a0fc141ecd2d14646f1af040bd26c0e0c2887ea3f77b1be6c',R,G+'marks_code_dynamic_read.expected',F1,'A','Observed; PeekArea; main_case','const/required/immutable/independent как аргументы в коде — вызываемое читает их (пин: seen 1234567)','20',
 'БАЗА ЖИВА (run-3142): выход 0, граф после = .expected ТОЧНО. Перевод (правило 48: помеченные объявления в DATA main_case, run-3147): выход 0, seen 1234567 = pin ТОЧНО.'),
(G+'marks_data_dynamic_private.lm3','f75ea1a55a476096b2661c38375d934271fb5575801c2c29216cfa042dbd78b7',R,G+'marks_data_dynamic_private.expected',F1,'B','(история, правило 20; private — предмет) Observed; PeekArea; main_case','private прячет объявления в данных метода: вызываемое не находит','20',
 'ИСТОРИЯ по правилу 20/-67: предмет — private. Перевод не делается (история).'),
(G+'marks_data_dynamic_public.lm3','20a55a0ffe4e7460375105bf2bcc9530c297c6de0a80b0d04fc66f6a1c05ed31',R,G+'marks_data_dynamic_public.expected',F1,'A','Observed; PeekArea; main_case (a; b; main)','объявления данных main без private: вызываемое читает их (пин: seen 12)','20',
 'БАЗА ЖИВА (run-3142): выход 0, граф после = .expected ТОЧНО. Перевод (правило 48, run-3147): выход 0, seen 12 = pin ТОЧНО.'),
(G+'marks_data_dynamic_read.lm3','b726baa40451eb5f9913cd4c60931884f23e3a84482b54ca7a52ddb3f5ae48e0',R,G+'marks_data_dynamic_read.expected',F1,'A','Observed; PeekArea; main_case','const/required/immutable/independent в данных метода — вызываемое читает (пин: seen 1234567)','20',
 'БАЗА ЖИВА (run-3142): выход 0, граф после = .expected ТОЧНО. Перевод (правило 48, run-3147): выход 0, seen 1234567 = pin ТОЧНО.'),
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
