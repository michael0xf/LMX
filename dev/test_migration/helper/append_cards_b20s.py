import io, hashlib, os
NL = chr(10)
BS = chr(92)
O = r'C:\Nyasha_Planet\LMX\selfbuild\tests\graph'
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
G = 'selfbuild/tests/graph/'
CARRIER = 'Текст уже в текущих формах (аудит прежних форм чист): перенос не требуется, оригинал — носитель.'
ROWS = [
 ('checks_pointer_null_path_write','A','Observed; main_case (A; p; main)',
  'запись по пути через обнулённую ссылку p' + BS + 'v := 5 — отказ 4',
  'Негативный: БАЗА 4 (run-3266). Перевод (run-3272): отказ 4 = pin. КОНТРОЛЬ (-55, run-3267): та же запись без обнуления — выход 0; отличается только обнулением.'),
 ('checks_pointer_null_step','A','Observed; main_case (A; p; k; main)',
  'чтение по пути через обнулённую ссылку k := p' + BS + 'v — отказ 3',
  'Негативный: БАЗА 3 (run-3266). Перевод (run-3273): отказ 3 = pin. КОНТРОЛЬ (-55, run-3267): чтение без обнуления — выход 0.'),
 ('checks_pointer_nulled','A','Observed; main_case (A; p; main)',
  'обнуление ссылки p := 0 допустимо (пин: seen 1)',
  'БАЗА ЖИВА (run-3266): выход 0, граф после = .expected ТОЧНО. ' + CARRIER),
 ('checks_pointer_nulled_path','A','Observed (p; q); main_case (A; x; main)',
  'указатели через явный путь обнуляются нулём; обнулённый указатель печатается @: p 0 (пин: seen 1 — успех)',
  'Позитив: пин — УСПЕХ (seen 1, оба указателя обнулены). БАЗА 3 (run-3266) — прежняя форма САМА ПИНУ НЕ ОТВЕЧАЕТ (её q не обнулся, seen 0). Перевод (правило 48, run-3268): выход 0, seen 1, @: p 0, @: q int 0, все четыре записи — пин ТОЧНО; областная форма отвечает по пину лучше прежней. Контроль не требуется (строка — не отказ).'),
 ('checks_pointer_takes_number','A','Observed; main_case (A; p; main)',
  'p := 5 — число в ссылку на Structure: отказ 4',
  'Негативный: БАЗА 4 (run-3266). Перевод (run-3272): отказ 4 = pin. КОНТРОЛЬ (-55, run-3267): p := A — выход 0; отличается только значением.'),
 ('checks_reference_int_takes_structure','A','Observed; main_case (A; x; q; main)',
  'q := A — Structure в int-ссылку: отказ 4',
  'Негативный: БАЗА 4 (run-3266). Перевод (run-3272): отказ 4 = pin. КОНТРОЛЬ (-55, run-3267): q := @x — выход 0.'),
 ('checks_reference_path_int_takes_structure','A','Observed; main_case (A (B); x; q; main)',
  'Observed' + BS + 'q := A[0] — путь в int-ссылку: отказ 4',
  'Негативный: БАЗА 4 (run-3266). Переводы: вариант 1 (q в Observed, run-3268) — отказ 4, но контроль не печатал граф (2 варианта, run-3267/3269); вариант 3 (q в DATA main_case, run-3270): отказ 4 = pin. КОНТРОЛЬ (-55, run-3271): q := @x в main_case — выход 0; отличается только значением. Файл в batches — вариант 3.'),
 ('checks_reference_path_structure_takes_int','A','Observed (p); main_case (A; main)',
  'Observed' + BS + 'p := A[0] — путь-значение в ссылку на Structure: отказ 4',
  'Негативный: БАЗА 4 (run-3266). Перевод (run-3272): отказ 4 = pin. КОНТРОЛЬ (-55, run-3267): p := A — выход 0.'),
 ('checks_reference_structure_takes_int','A','Observed; main_case (A; x; p; main)',
  'p := @x — адрес в ссылку на Structure: отказ 4',
  'Негативный: БАЗА 4 (run-3266). Перевод (run-3272): отказ 4 = pin. КОНТРОЛЬ (-55, run-3267): p := A — выход 0.'),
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
