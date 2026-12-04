import io, hashlib, os
NL = chr(10)
BS = chr(92)
O = r'C:\Nyasha_Planet\LMX\selfbuild\tests\graph'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
G = 'selfbuild/tests/graph/'
ROWS = [
 ('caller_place_write_stays_local','A','Observed (Holder; Source); WorkArea; RunArea; main_case',
  'голая запись work() x := 9 идёт в x запуска run; seen 9; Source' + BS + 'x и ячейка Holder держат 1',
  'БАЗА ЖИВА (run-3238): выход 0, граф после = .expected ТОЧНО. Перевод (правило 48: Holder/Source вложены в Observed как в оригинале, адрес Observed' + BS + 'Holder[0] := @(Observed' + BS + 'Source' + BS + 'x) сохранён, run-3240): выход 0, seen 9, x 1, x 1 = pin ТОЧНО — прозрачное место вызывающего работает.'),
 ('bind_autofill_written_uninit_source','A','Observed; CArea; main_case',
  'C без значения x берёт одноимённое место непосредственного вызывающего (Main x 9): out 9 (автозаполнение)',
  'БАЗА: прогон 3 (run-3238; прежний блок C в корне). Перевод (правило 48: C — область с незаписанным формалом, main пишет x := 9 и вызывает, run-3240): выход 0, out 9 = pin ТОЧНО — автозаполнение от вызывающего работает.'),
]
count = 0
paths_now = set()
for r in open('cards.tsv','rb').read().decode('utf-8').split(NL):
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#') and p[0] != 'path':
        paths_now.add(p[0])
rows = open('cards.tsv','rb').read()
if not rows.endswith(NL.encode('utf-8')): rows += NL.encode('utf-8')
rlist = rows.decode('utf-8').split(NL)
if rlist and rlist[-1] == '': rlist = rlist[:-1]
for n, cls, areas, q, note in ROWS:
    path = G + n + '.lm3'
    if path in paths_now: continue
    sha = hashlib.sha256(open(os.path.join(O, n + '.lm3'),'rb').read()).hexdigest()
    rlist.append(chr(9).join([path, sha, R, path.replace('.lm3','.expected'), F1, cls, areas, q, '20', note]))
    count += 1
text = NL.join(rlist)
if not text.endswith(NL): text += NL
io.open('cards.tsv','w',encoding='utf-8',newline='').write(text)
print('appended', count)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
