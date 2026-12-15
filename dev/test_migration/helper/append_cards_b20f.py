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
A_ORIG = 'БАЗА ЖИВА (run-3092): граф после = .expected ТОЧНО'
SH = 'Перевод — форма batch-20: формалы в DATA области, тело в скобках, вызов по пути (правило 48).'
new_cards = [
(G+'declsel_t01.lm3','eee302ae5bbc0aabf310f8b4014d5875294fde35b805c9caf17500b2a8033e6a',R,G+'declsel_t01.expected',F1,'A','Observed; FArea; main_case','одна объявка с одним формалом; вызов с одним значением','20',
 A_ORIG+' (seen 10). '+SH+' Перевод (run-3094): выход 0, seen 10 = pin ТОЧНО.'),
(G+'declsel_t02.lm3','780483d22c28c49e12a865f59c15c811040f146285a3f5080cfa97b4ef78fd99',R,G+'declsel_t02.expected',F1,'A','Observed; FArea; main_case (M; S; main)','одна объявка с формалом-моделью; Structure целым, не раскрывается — решает допуск','20',
 'БАЗА: построение 5 (run-3092). '+SH+' Перевод (run-3094): выход 0, seen 7 = pin ТОЧНО — S принята целым в формал-ссылку @: v M.'),
(G+'declsel_t02b.lm3','5fc726b82751e21d12d6822b4456fda963571865ab990a9f44848dd25fe6afb5',R,G+'declsel_t02b.expected',F1,'A','Observed; HArea; main_case (One; main)','Structure к int-формалу: поле x называет формал (пин: seen 9)','20',
 A_ORIG+' (seen 9). '+SH+' Перевод (run-3094): выход 0, seen 9 = pin ТОЧНО.'),
(G+'declsel_t02c.lm3','a23f5ca777526b329c739ec4c59d2ff10306ff7cf33bceaa1b362af47447658a',R,G+'declsel_t02c.expected',F1,'A','Observed; HArea; main_case (One; main)','поле названо y, не x — имя не называет формал; отказ (R86)','20',
 'БАЗА: прогон 4 (run-3092). '+SH+' Перевод (run-3095): отказ 4 = закреплённый. КОНТРОЛЬ (-55, run-3094): то же с полем x — выход 0, seen 9; отличается только названной причиной.'),
(G+'declsel_t02d.lm3','ef54d5791c639cec295dfe797d7772c048f1090e5e2ee81f6f6d69aa83fe86e3',R,G+'declsel_t02d.expected',F1,'A','Observed; HArea; main_case (One; main)','One с ОДНОЙ безымянной Structure внутри; h(One) отказ (R89)','20',
 'БАЗА: прогон 4 (run-3092). '+SH+' One с группой-обёрткой. Перевод (run-3095): отказ 4 = закреплённый. КОНТРОЛЬ (-55, run-3094): поле без обёртки — выход 0, seen 9; отличается только обёрткой.'),
(G+'declsel_t03.lm3','fb72893b9402b228074e28a1ce3cdb808922b0d6942d77839decbf68b886d8ec',R,G+'declsel_t03.expected',F1,'A','Observed; FArea; main_case (S; main)','два формала; поля S подходят формалам, S целым — нет (пин: seen 34)','20',
 A_ORIG+' (seen 34). '+SH+' Перевод (run-3094): выход 0, seen 34 = pin ТОЧНО — поля S встали на формалы.'),
(G+'declsel_t04.lm3','7cb8c4fea846801e955d75b1047286b495bc55560faeadbd8e228c8c28f61d10',R,G+'declsel_t04.expected',F1,'A','Observed; TwoArea; main_case (M; A; main)','два формала; Structure подходит первому целым, поля формалам не подходят (пин: seen 73)','20',
 'БАЗА: построение 5 (run-3092). '+SH+' Перевод (run-3094): выход 0, seen 73 = pin ТОЧНО — A целым в @: v, n по умолчанию 3.'),
(G+'declsel_t05.lm3','71eba2e3b9f36fd2d203fca8c5b27da85c778fdb2177127f04f547f2df05377e',R,G+'declsel_t05.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','два формала; обе прочитки Structure подходят — неоднозначность','20',
 'ИСТОРИЯ по -61/-65: свидетельство — неоднозначность прочиток объявления. БАЗА: построение 5 (run-3092). Переписывание по -61 не делается.'),
(G+'declsel_t06.lm3','e8e094b1a3b8dcf22a00320b900e34c3005c8b9d260a2326f0c1f40c4031dc84',R,G+'declsel_t06.expected',F1,'A','Observed; FArea; main_case (M1; Inner; Pair; main)','аргумент целым под именем первого формала: f(a := Pair) (пин: seen 45)','20',
 'БАЗА: построение 5 (run-3092). '+SH+' Перевод (run-3094): выход 0, seen 45 = pin ТОЧНО — Pair целым под именем a, a\\b = 4, b по умолчанию 5.'),
(G+'declsel_t07.lm3','5b65694b08f02a4f1d5e143510d06fdf68000b2522622e51fdaa0f71ad003bce',R,G+'declsel_t07.expected',F1,'A','Observed; FArea; main_case','второй формал берёт умолчание при одном значении (пин: seen 75)','20',
 A_ORIG+' (seen 75). '+SH+' Перевод (run-3094): выход 0, seen 75 = pin ТОЧНО.'),
(G+'declsel_t08.lm3','6631f68f26b8cc4dcd5e9847f1502cb72f201e92542bebbe72bfa3b3d4b82809',R,G+'declsel_t08.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','две объявки f(a) / f(a; required b); Structure не раскрывается для второй (R82)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями одного имени. БАЗА: построение 5 (run-3092). Переписывание по -61 не делается.'),
(G+'declsel_t09.lm3','7692e32fe0618bc6bd09405267fa2fa1105c5b8239652c93138a860c72f5844f',R,G+'declsel_t09.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','две объявки; Structure подходит обеим прочиткам — неоднозначность (R82)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями одного имени. БАЗА: построение 5 (run-3092). Переписывание по -61 не делается.'),
(G+'declsel_t10.lm3','7908585918ad4db666647e781b80e963367ca6706ce64bfd59e3da829544fcac',R,G+'declsel_t10.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','две объявки; вызов с двумя значениями идёт во вторую (R82)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями одного имени. БАЗА: построение 5 (run-3092). Переписывание по -61 не делается.'),
(G+'declsel_t11.lm3','11001499a85bd452ad7e1bc7dd1dd5b72a4c81e2a972b5b93e63127b1d299ede',R,G+'declsel_t11.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','две объявки; Structure с двумя полями выбирает первую (R82)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями одного имени. БАЗА ЖИВА (run-3092): выход 0, граф после = .expected ТОЧНО — прежний текст отвечает сам, но неизменённый прежний текст не перенос (-65); переписывание по -61 не делается.'),
(G+'declsel_t12.lm3','6da41850d0f3174a1bd4a20bd65338eb40cc8563213491600f1735e2c52061dc',R,G+'declsel_t12.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','две объявки; Structure с тремя полями выбирает вторую (R82)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями одного имени. БАЗА ЖИВА (run-3092): выход 0, граф после = .expected ТОЧНО — прежний текст отвечает сам, но неизменённый прежний текст не перенос (-65); переписывание по -61 не делается.'),
(G+'declsel_t13.lm3','a7ab6b1409a1e40eaee40752de45d722a36cd04f37805bd85ee1f21627f1a13f',R,G+'declsel_t13.expected',F1,'A','Observed; FArea; main_case','required-второй формал, вызов с одним значением: пары нет — отказ (R82)','20',
 'БАЗА: прогон 5 (run-3092). '+SH+' Перевод (run-3096): отказ 5 = закреплённый. КОНТРОЛЬ (-55, run-3094): f(7; 8) — выход 0, seen 78; отличается только значением второго.'),
(G+'declsel_t14.lm3','0817430d6829808418a843c04e3749617ef042a9c78d738e4d89941010602e6f',R,G+'declsel_t14.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','две объявки с тем же числом формалов; вызов подходит обеим — перекрытие, отказ','20',
 'ИСТОРИЯ по -61/-65: свидетельство — выбор (перекрытие) между двумя объявлениями одного имени. БАЗА: прогон 3 (run-3092). Переписывание по -61 не делается.'),
(G+'declsel_launch_calls.lm3','fbb42d71585bd0c3aace337783066267ab3efa24a08aa3b2388e4b2090c5f2ed',R,G+'declsel_launch_calls.expected',F1,'B','(попытки в drafts/) Observed; FooArea; C; MainArea','запуск блока с одной записью-вызовом: call(C) (пин .expected: seen 1)','20',
 'БАЗА строится, ответ 3 (run-3088). ПОПЫТКА с сохранённой формой call(C) (правило 48, run-3091): ответ 3 — запуск call(C) маршрутом не исполняется (структурная голова в коде). Замена C() проходила (seen 1 = pin, run-3089), НО меняет проверяемую конструкцию — не A (-65). B с кодом 3. Тексты в drafts/ (.rule48-callC, .rule48).'),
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
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
emptybatch = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) == 10 and r.split(chr(9))[8] == '']
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| empty batch:', emptybatch if emptybatch else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
import collections
c20 = collections.Counter(r.split(chr(9))[5] for r in b2.decode('utf-8').split(NL) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '20')
print('batch 20:', dict(c20))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
