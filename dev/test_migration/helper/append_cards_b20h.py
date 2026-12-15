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
COMMON = 'Перевод (правило 48): блок C в DATA main_case; форма call(...) сохранена дословно.'
new_cards = [
(G+'declsel_c01.lm3','e0408f4164e705b74f5c540c96fca201cb8cb51d01893ff25cccc0b3879276eb',R,G+'declsel_c01.expected',F1,'A','Observed; main_case (C; main)','блок кода в данных main вызывается call(C) и исполняется (пин: seen 7)','20',
 'БАЗА ЖИВА (run-3103): выход 0, seen 7, граф после = .expected ТОЧНО. '+COMMON+' Перевод (run-3104): выход 0, seen 7 = pin ТОЧНО — запуск call(C) исполняет записи блока.'),
(G+'declsel_c02.lm3','2b436196a1d4c77e206d5fedfacdb2fafdd7b3ebc51c9b6cc08179ec9a96cd3f',R,G+'declsel_c02.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','call(P), P держит ссылку на данные и ссылку на код: обе прочитки допускаются — неоднозначность (fable Q2, R80)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — неоднозначность прочиток (W и E подходят одному объявлению). БАЗА: построение 5 (run-3103). Переписывание по -61 не делается.'),
(G+'declsel_c03.lm3','5e9672d9d4656e636ab5a16f2df25625d9215bb9a1862094ea4e1f4d363ed063',R,G+'declsel_c03.expected',F1,'B','(попытка в drafts/) Observed; main_case (D; C; P; main)','call(code := P): именованный аргумент не раскрывается; P сама исполняется, затем вызов пишет seen (пин: seen 9)','20',
 'БАЗА: построение 5 (run-3103). ПОПЫТКА (правило 48, D/C/P областями, форма call(code := P) сохранена; run-3104/3106-диагностика): выход 0, но вызов НЕ исполняет P — без последней записи seen 0 (было бы 5 от C-записи D\\x); механика «P сама исполняется» не воспроизведена, финальная 9 совпадала бы только написанием из main. B-расхождение. Текст в drafts/.'),
(G+'declsel_c04.lm3','1a9bfc0c51cab09f672fe5afe70d9d1c21ff22b1dce3eb907d638760b0cfa933',R,G+'declsel_c04.expected',F1,'A','Observed; main_case (C; main)','блок двух безымянных присваиваний с одним аргументом: попытка раскрытия отклонена, блок исполняется (R92; пин: seen 11)','20',
 'БАЗА ЖИВА (run-3103): выход 0, seen 11, граф после = .expected ТОЧНО. '+COMMON+' Перевод (run-3104): выход 0, seen 11 = pin ТОЧНО.'),
(G+'declsel_c05.lm3','5ad5bc591617cf12eb6f872ab32aef6f78beac767020b8ae8101ca3c51ed581a',R,G+'declsel_c05.expected',F1,'A','Observed; main_case (C; main)','блок трёх безымянных присваиваний: попытка раскрытия отклонена, блок исполняется (R92; пин: seen 111)','20',
 'БАЗА ЖИВА (run-3103): выход 0, seen 111, граф после = .expected ТОЧНО. '+COMMON+' Перевод (run-3104): выход 0, seen 111 = pin ТОЧНО.'),
(G+'declsel_c06.lm3','06dfba8513ae52498b13102b736d89699fb9564aaa9d4986d534d12783069fb2',R,G+'declsel_c06.expected',F1,'A','Observed; main_case (C; main)','блок одного безымянного присваивания: раскрытая прочитка не находит формы — блок исполняется (пин: seen 1)','20',
 'БАЗА ЖИВА (run-3103): выход 0, seen 1, граф после = .expected ТОЧНО. '+COMMON+' Перевод (run-3104): выход 0, seen 1 = pin ТОЧНО.'),
(G+'declsel_c07.lm3','ce199464fad1377d4844e9a83432939ea67d1a1af3fcf33a5d48f08fc14629e3',R,G+'declsel_c07.expected',F1,'A','Observed; main_case (C; main)','блок четырёх безымянных присваиваний: формы с четырьмя формалами нет — блок исполняется (пин: seen 1111)','20',
 'БАЗА ЖИВА (run-3103): выход 0, seen 1111, граф после = .expected ТОЧНО. '+COMMON+' Перевод (run-3104): выход 0, seen 1111 = pin ТОЧНО.'),
(G+'declsel_c08.lm3','ae3495b157108afc9e7f3e91cbc1472d995fda5aeaf9f30b493b838488c38aec',R,G+'declsel_c08.expected',F1,'A','Observed; main_case (C; main)','блок двух присваиваний вызван именованным аргументом: аргумент не раскрывается — блок исполняется (пин: seen 11)','20',
 'БАЗА ЖИВА (run-3103): выход 0, seen 11, граф после = .expected ТОЧНО. '+COMMON+' Форма call(code := C) сохранена (в графе call: (:= code C)). Перевод (run-3104): выход 0, seen 11 = pin ТОЧНО.'),
(G+'declsel_c10.lm3','17d371025231ed9b23a205a254940ba3ad4fd517f3e3f9edb706c9a2f1494530',R,G+'declsel_c10.expected',F1,'B','(попытка в drafts/) Observed; FooArea; BarArea; C; MainArea','call(C) над данными main, C держит две подпрограммы foo и bar (пин: seen 11)','20',
 'БАЗА строится, ответ 3 (run-3103; прежний текст, C в корне). ПОПЫТКА (правило 48, записи C — вызовы по видимым именам, форма call(C) сохранена; run-3104): ответ 3 — запуск call(C) с C в КОРНЕ не исполняется (структурная голова в коде). Замечание: тот же запуск с C в DATA main_case исполняется (c01/c04–c08). Текст в drafts/.'),
(G+'declsel_c11.lm3','0c2f6627562854c6d5d5a13254e6de3737fb913fe4ebd474b36312af41ffe0b5',R,G+'declsel_c11.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','поле Inner читается как фактический: к [code] — обе прочитки разрешают call(C): неоднозначность 3 (W и E)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — неоднозначность прочиток (W и E подходят одному объявлению). БАЗА: построение 5 (run-3103). Переписывание по -61 не делается.'),
(G+'declsel_c12.lm3','94aedc6323353a2699a8b1a15d77e46760ae1370c71561c5eba3f7a092991baf',R,G+'declsel_c12.expected',F1,'B','(история, без переписывания) Observed; main (sub, оригинал)','поле @: code D, code := D — обе прочитки разрешают call(C): неоднозначность 3 (W и E)','20',
 'ИСТОРИЯ по -61/-65: свидетельство — неоднозначность прочиток (W и E подходят одному объявлению). БАЗА: построение 5 (run-3103). Переписывание по -61 не делается.'),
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
