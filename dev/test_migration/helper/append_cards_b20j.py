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
NOCUR = 'Дескрипторная/сливная форма создания функций не имеет записи в текущем grammarе — перенос невозможен; неизменённый прежний текст не перенос (-65).'
new_cards = [
(G+'fn_alias_call.lm3','eb6674b33dfb7ca352f7c4441898923ed3ee9a2cacd1ec0be7998f1649f41850',R,G+'fn_alias_call.expected',F1,'A','Observed; FArea; main_case (h; r; s; main)','h := f — ссылка на функцию; r := h(3) применяет связанную h один раз','20',
 'БАЗА ЖИВА (run-3122): выход 0, граф после = .expected ТОЧНО. Перевод (правило 48, @: h FArea\\f в DATA main_case, run-3126): выход 0, Observed r 3, s 3 = pin ТОЧНО.'),
(G+'fn_author_forms.lm3','177dd6a565fd96a11bac189fe7708ddaddd063c5081e9837de3fcf6ed735bc6a',R,G+'fn_author_forms.expected',F1,'B','(корень, оригинал)','авторские формы дескриптора: fn создаёт test/test2 по значениям строк; вызов отвечает 5','20',
 'БАЗА (run-3122): ответ 5 = закреплённому в свидетеле (неизвестный результат ещё не исполняется; ответ 5 у r). '+NOCUR),
(G+'fn_bad_args.lm3','bddd44a748610dde9212fa71facd9ecca8b1d9dfd76845ae31b50e65209129d9',R,G+'fn_bad_args.expected',F1,'B','(корень, оригинал)','каждый фактический приёмника принимается своим формалом до вычисления следующего; args := 7 — отказ 5 до touch()','20',
 'БАЗА (run-3122): ответ 5 = закреплённому в свидетеле (touch() не исполняется, Box\\hits 0; at_end 0 через finally корня). '+NOCUR),
(G+'fn_name_call.lm3','d1ecde81dc48fcf391e2558dc4352058829a1d315a0ad1c18f65e440d9e5b4a6',R,G+'fn_name_call.expected',F1,'B','(корень, оригинал)','Frame name: 7 — применение name(7), не метка аргумента; приёмник отказывает 5','20',
 'БАЗА (run-3122): ответ 5 = закреплённому в свидетеле. '+NOCUR),
(G+'fn_name_collision.lm3','83b7e6ead7ebc05d00f93713e451a8851e6c6fa8d8e0fef94bd6dbb4fcabc495',R,G+'fn_name_collision.expected',F1,'B','(корень, оригинал)','name := k3 связывает имя части и создаёт k3; name остаётся вызываемым (name(2) 200, один вызов)','20',
 'БАЗА ЖИВА (run-3122): выход 0, r1 3, r2 200, c 1 = .expected, граф после ТОЧНО. '+NOCUR),
(G+'fn_named_supply.lm3','8b92fd4f31d1c69fca283bc4e5cb4755698ad900bcbf283e2ce71b3cc0128c08',R,G+'fn_named_supply.expected',F1,'B','(корень, оригинал)','общий байндер fn/sub: дескрипторы k1–k6, s1, строковые имена t1/t2/"t\\x33"=t3','20',
 'БАЗА ЖИВА (run-3122): выход 0, граф после = .expected ТОЧНО (весь набор оракулов: r1 5, r2 12, r3 6, r4 42, r5 31, c3 2, r6 7, r7 9, r8 10, total 6, r9 101, r10 202, r11 303). '+NOCUR),
(G+'fn_new_name.lm3','d28127d37cea22e4b8860fa5a409df2cc87fc8594e1f8219ef3298acca7a6443',R,G+'fn_new_name.expected',F1,'B','(корень, оригинал)','fn: g merge(f1, f2) — слияние двух функций в новую g','20',
 'БАЗА (run-3122): ответ 3; пин — успешные наблюдатели (r1 15, r2 17, r3 39, c1 1, c2 2, s1 1, s2 1). Слияние не воспроизведено маршрутом. '+NOCUR),
(G+'fn_prepared.lm3','97ccec1c4a3a3d84b0b66a6a33716d89b4a965eda29f7b33fb011529022b27c9',R,G+'fn_prepared.expected',F1,'B','(корень, оригинал)','fn: prepared поставляет дескриптор по именам; fn: other prepared — та же Structure с отдельным именем','20',
 'БАЗА (run-3122): ответ 3; пин — успешные наблюдатели. Поставка дескриптора не воспроизведена. '+NOCUR),
(G+'fn_without_name.lm3','bb04e76e75f4059023178e51af32c2c5ce3bc523fc013556c0a2d89f2bb1d4be',R,G+'fn_without_name.expected',F1,'B','(корень, оригинал)','применение без имени fn: merge(f1, f2) — отказ 5 там, где обход его достигает','20',
 'БАЗА (run-3122): ответ 5 = закреплённому в свидетеле. КОНТРОЛЬ невозможен: всякая форма merge отказывает в маршруте (fn_new_name: 3). '+NOCUR),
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
