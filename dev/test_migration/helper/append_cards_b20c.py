import io, hashlib, os
NL = chr(10)
BASE = r'C:\Nyasha_Planet\LMX\dev\test_migration\helper'
SRC = r'C:\Nyasha_Planet\LMX\selfbuild\tests\graph'
b = open(os.path.join(BASE,'cards.tsv'),'rb').read()
if not b.endswith(NL.encode('utf-8')):
    b += NL.encode('utf-8')
rows = b.decode('utf-8').split(NL)
if rows and rows[-1] == '':
    rows = rows[:-1]
B = chr(92)
G = 'selfbuild/tests/graph/'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
new_cards = []
def card(path, sha, exp, cls, areas, q, batch, note):
    new_cards.append((path, sha, R, exp, F1, cls, areas, q, batch, note))
def sha_of(name):
    for ext in ('.lm3', '.lm2'):
        src = os.path.join(SRC, name + ext)
        if os.path.exists(src):
            return hashlib.sha256(open(src,'rb').read()).hexdigest()
    return 'NOTFOUND'
card(G+'declsel_both_readings.lm2', sha_of('declsel_both_readings'), G+'declsel_both_readings.expected','B','(пример в drafts/) Observed; Any; FrameValueArea; Env (Written; Pass)','раскрытие по аргументам (both readings, R89/R94)','20',
 'ПОПЫТКА (структура правила 48): перевод в drafts/. БАЗА: 3 (живая — неоднозначность двух прочтений R89/R94); черновик (run-3075): 0, via_whole 0 — расхождение: неоднозначность не воспроизведена. Witness — раскрытие по аргументам; формы Env/Written/Pass с const: сохранены. Правило 46/48.')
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
io.open(os.path.join(BASE,'cards.tsv'), 'w', encoding='utf-8', newline='').write(text)
print('appended', count)
b2 = open(os.path.join(BASE,'cards.tsv'),'rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
