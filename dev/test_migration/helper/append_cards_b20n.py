import io, hashlib
NL = chr(10)
BS = chr(92)
b = open('cards.tsv','rb').read().decode('utf-8')
rows = b.split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
NODE_FAIL = ('Граница маршрута: слово node не разрешается в областной форме (попытки: запуск из корня — 3, '
             'запуск из main — 3; в прежней форме node работает — базы живы).')
new_cards = [
(G+'node_assign.lm3','NOHASH',R,G+'node_assign.expected',F1,'B','(попытки в drafts/) FArea; (корень)',
 'node := value ничего не перепривязывает: конструкция отказывает — ответ 2','20',
 'БАЗА: построение 2 = pin (run-3153). ПОПЫТКА (правило 48, node := 5 в теле fn области, run-3162): построение 2 = pin — отказ воспроизводится. КОНТРОЛЬ невозможен: запись сквозь пространство node' + BS + 'hits в областной форме отказывает 3 (три попытки: run-3161 контроль, run-3163, run-3164 — fn в корне, в DATA main_case). Без проходящего контроля — B с кодом 2 (-55). Тексты в drafts/.'),
(G+'node_bare_local.lm3','NOHASH',R,G+'node_bare_local.expected',F1,'B','(попытки в drafts/) Observed; ProbeArea; main_case',
 'x := x + 1 — запись в место вызывающего; node' + BS + 'x := 30 — сквозь пространство (пин: r 1130, x 30)','20',
 'БАЗА ЖИВА (run-3153): выход 0, граф после = .expected ТОЧНО. ПОПЫТКИ (правило 48): запуск probe из корня (run-3161) и из main (run-3163) — оба: ' + NODE_FAIL + ' Тексты в drafts/ (.rule48, .rule48b).'),
(G+'node_declare.lm3','NOHASH',R,G+'node_declare.expected',F1,'A','main_case; Observed',
 'node — слово языка, никакая форма его не связывает: int: node 5 отказывает — 2','20',
 'Негативный: БАЗА построение 2 = pin (run-3153). Перевод (правило 48, int: node 5 в DATA main_case, run-3166): построение 2 = pin. КОНТРОЛЬ (-55, run-3165): имя node5 — выход 0, seen 1; отличается только именем.'),
(G+'node_fn_name.lm3','NOHASH',R,G+'node_fn_name.expected',F1,'A','FArea; Observed; main_case',
 'вызываемое нельзя назвать node: fn: node отказывает — 2','20',
 'Негативный: БАЗА построение 2 = pin (run-3153). Перевод (run-3166): построение 2 = pin. КОНТРОЛЬ (-55, run-3165): имя node5 — выход 0, r 1.'),
(G+'node_formal.lm3','NOHASH',R,G+'node_formal.expected',F1,'A','PutArea; Observed; main_case',
 'формал нельзя назвать node: sub: put (int: node) отказывает — 2','20',
 'Негативный: БАЗА построение 2 = pin (run-3153). Перевод (run-3166): построение 2 = pin. КОНТРОЛЬ (-55, run-3165): формал nodex — выход 0, hits_out 1.'),
(G+'node_if_body.lm3','NOHASH',R,G+'node_if_body.expected',F1,'B','(попытки в drafts/) Observed; FArea; main_case',
 'if: 1 -- node' + BS + 'hits := 6; return: node' + BS + 'hits (пин: hits 6, r 6)','20',
 'БАЗА ЖИВА (run-3153): выход 0, граф после = .expected ТОЧНО. ПОПЫТКИ (правило 48): запуск из корня (run-3161) и из main (run-3163) — оба: ' + NODE_FAIL + ' Тексты в drafts/.'),
(G+'node_inner_read.lm3','NOHASH',R,G+'node_inner_read.expected',F1,'B','(попытки в drafts/) Observed; OuterArea (InnerArea); main_case',
 'inner читает node' + BS + 'total — пространство над запуском inner = данные outer (пин: seen 7)','20',
 'БАЗА ЖИВА (run-3153): выход 0, граф после = .expected ТОЧНО. ПОПЫТКИ (правило 48; InnerArea в DATA OuterArea): запуск outer из корня (run-3161) и из main (run-3163) — оба: ' + NODE_FAIL + ' Тексты в drafts/.'),
(G+'node_inner_write.lm3','NOHASH',R,G+'node_inner_write.expected',F1,'B','(попытки в drafts/) Observed; OuterArea (InnerArea); main_case',
 'inner пишет node' + BS + 'total := total + 5; outer не перечитывает рабочее значение: first 4, second 9, cell 14','20',
 'БАЗА ЖИВА (run-3153): выход 0, граф после = .expected ТОЧНО. ПОПЫТКИ (правило 48): запуск из корня (run-3161) и из main (run-3163) — оба: ' + NODE_FAIL + ' Тексты в drafts/.'),
(G+'node_quoted.lm3','NOHASH',R,G+'node_quoted.expected',F1,'A','main_case; Observed',
 'закавыченное написание node — тоже node: объявление отказывает — 2','20',
 'Негативный: БАЗА построение 2 = pin (run-3153). Перевод (run-3166): построение 2 = pin. КОНТРОЛЬ (-55, run-3165): имя node5 — выход 0, seen 1.'),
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
import os, hashlib as hl
for c in new_cards:
    src = os.path.join(r'C:\Nyasha_Planet\LMX\selfbuild\tests\graph', os.path.basename(c[0]))
    if os.path.exists(src):
        real = hl.sha256(open(src,'rb').read()).hexdigest()
        for i, r in enumerate(rows):
            p = r.split(chr(9))
            if len(p) == 10 and p[0] == c[0] and p[1] == 'NOHASH':
                p[1] = real
                rows[i] = chr(9).join(p)
text = NL.join(rows)
if not text.endswith(NL):
    text += NL
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(text)
print('appended', count)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
emptybatch = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) == 10 and r.split(chr(9))[8] == '']
nohash = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if 'NOHASH' in r or 'PLACEHOLDER' in r]
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| empty batch:', emptybatch if emptybatch else 'NONE', '| NOHASH/PLACEHOLDER left:', nohash if nohash else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hl.sha256(b2).hexdigest())
