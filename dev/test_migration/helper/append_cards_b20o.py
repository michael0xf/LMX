import io, hashlib, os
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
O = r'C:\Nyasha_Planet\LMX\selfbuild\tests\graph'
DESC = 'Дескрипторная форма создания функций (fn: bad BadArgs int и родня) не имеет записи в текущем grammarе — перенос невозможен; неизменённый прежний текст не перенос (-65).'
new_cards = [
(G+'formal_descriptor_refused.lm3',R,G+'formal_descriptor_refused.expected','B','(корень, оригинал)','fn: parts — дескриптор без частей; отказ, after не вычисляется','20',
 'БАЗА ЖИВА (run-3173): выход 0, граф после = .expected ПОРАЗГОВОРНО (before вычислен, after — нет). '+DESC),
(G+'formal_empty_structure_refused.lm3',R,G+'formal_empty_structure_refused.expected','B','(корень, оригинал)','args := BadArgs — пустая Structure как формал дескриптора; отказ','20',
 'БАЗА ЖИВА (run-3173): выход 0, граф после = .expected ПОРАЗГОВОРНО. '+DESC),
(G+'formal_named_structure_refused.lm3',R,G+'formal_named_structure_refused.expected','B','(корень, оригинал)','args := BadArgs с именованной Structure; отказ','20',
 'БАЗА ЖИВА (run-3173): выход 0, граф после = .expected ПОРАЗГОВОРНО. '+DESC),
(G+'formal_noncell_refused.lm3',R,G+'formal_noncell_refused.expected','B','(корень, оригинал)','fn: bad BadArgs int — не-ячейка как формал; отказ','20',
 'БАЗА ЖИВА (run-3173): выход 0, граф после = .expected ПОРАЗГОВОРНО. '+DESC),
(G+'formal_qualified_structure_refused.lm3',R,G+'formal_qualified_structure_refused.expected','B','(корень, оригинал)','квалификация не делает обычную Structure объявлением места: @: BadArgs (const: (Model: p)) + fn: bad BadArgs int — отказ 5','20',
 'БАЗА (run-3173): прогон отвечает 5. '+DESC),
(G+'formal_quoted.lm3',R,G+'formal_quoted.expected','B','(попытки в drafts/) Observed; DescriptionArea; IdentityArea; EscapedArea; main_case','закавыченные идентификаторы и простые имена — один канонический адрес (пины: result 7, arity 2, escaped_arity 1, escaped_result 8)','20',
 'БАЗА ЖИВА (run-3173): выход 0, граф после = .expected ПОРАЗГОВОРНО. ПОПЫТКИ (правило 48): описания областей с закавыченными именами — закавыченные имена работают (result 7 в попытке 1, run-3174; `a``b` декодируется в a`b), но чтение length данных через путь отказывает 3 (попытка 1: length(fn\\data), попытка 2: length(area\\data), run-3175). Расхождение. Тексты в drafts/ (.rule48, .rule48b).'),
(G+'formal_quoted_node_refused.lm3',R,G+'formal_quoted_node_refused.expected','B','(корень, оригинал)','закавыченное написание не обходит зарезервированное имя формала: @: BadArgs (char: `node`) + fn: bad — отказ 5','20',
 'БАЗА (run-3173): прогон отвечает 5. '+DESC),
(G+'formal_structure_refused.lm3',R,G+'formal_structure_refused.expected','B','(корень, оригинал)','fn: bad BadArgs int (return: 7) — Structure как формал с кодом; отказ','20',
 'БАЗА ЖИВА (run-3173): выход 0, граф после = .expected ПОРАЗГОВОРНО. '+DESC),
]
count = 0
paths_now = set()
for r in rows:
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#') and p[0] != 'path':
        paths_now.add(p[0])
for path, R2, exp, cls, areas, q, batch, note in new_cards:
    if path in paths_now:
        continue
    name = os.path.basename(path)
    sha = hashlib.sha256(open(os.path.join(O, name), 'rb').read()).hexdigest()
    rows.append(chr(9).join([path, sha, R2, exp, F1, cls, areas, q, '20', note]))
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
