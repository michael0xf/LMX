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
CARRIER = 'Текст уже в текущих формах (@: области, прежних форм нет — аудит чист): перенос не требуется, оригинал — носитель.'
new_cards = [
(G+'call_code_statement.lm3','873b5e495557c8643e225284cc69e22f23ba52a9f9579ac82152c7d5726913fd',R,G+'call_code_statement.expected',F1,'A','Log; Sum; (корень)','call(code := Sum\\add) исполняет выбранную Structure над её parent: steps 12, after 1','20',
 'БАЗА ЖИВА (run-3223): выход 0, граф после = .expected ТОЧНО (steps 12, after 1). '+CARRIER),
(G+'call_literal_native_body.lm3','a3cbfa059a2c363f8dbac60dfa6f657da14c6a20727930ea67ebaa13918f3110',R,G+'call_literal_native_body.expected',F1,'A','Log; (корень)','call(code := (…; …)) — буквальный анонимный КОД как операнд: hits 7, seen 11','20',
 'БАЗА ЖИВА (run-3223): выход 0, граф после = .expected ТОЧНО (hits 7, seen 11). '+CARRIER),
(G+'call_args_positional.lm3','da86f2d6cc83b3994c5f897e76b020a8d88a675783fc2238a0d0d95a971f5930',R,G+'call_args_positional.expected',F1,'A','Counter; Sum; Args; main_case','двухместная форма по позиции call(Args Sum\\add): поля Args во входы a и b; steps 73','20',
 'БАЗА: прогон 3 (run-3223; прежние записи end:/Main:). Перевод (правило 48, области как написаны, форма call(Args Sum\\add) сохранена, run-3224): выход 0, steps 73 = pin ТОЧНО — запуск двухместной формы работает в областной форме.'),
(G+'call_args_named.lm3','9e9e4960fbc62851d2db9e52d39cac1724c50fb42b19dffe57b7db602d2a32b7',R,G+'call_args_named.expected',F1,'A','Counter; Sum; Args; main_case','именнованная форма call(args := Args; code := Sum\\add): steps 73','20',
 'БАЗА: прогон 3 (run-3223). Перевод (run-3224): выход 0, steps 73 = pin ТОЧНО.'),
(G+'call_args_value.lm3','6efa041996a44614969435b02a563b77fa1a165eb6f4109fa7bafec6c81a42c8',R,G+'call_args_value.expected',F1,'A','Sum2; Args2; Observed; main_case','r := call(Args2 Sum2\\add) — запуск с чтением результата: r 73','20',
 'БАЗА: прогон 3 (run-3223). Перевод (run-3224): выход 0, r 73 = pin ТОЧНО.'),
(G+'call_args_from_call.lm3','80844dd804b51c9d67481063f52a189c6522d22a35bad54ac944072e6f431c2b',R,G+'call_args_from_call.expected',F1,'A','Log; Host; Pick; Observed; main_case','код читается первым (как написано); args := Pick\\PickArgs() вычисляется: made 1, seen 7, after 1','20',
 'БАЗА: прогон 3 (run-3223; прежний node\\ в Pick). Перевод (run-3224): выход 0, made 1, seen 7, after 1 = pin ТОЧНО — вычисляемый операнд args работает.'),
(G+'call_code_from_call.lm3','def2e8284d429d64545d06917c704849db68a2a809bb1ca00eb1f92f03466ec3',R,G+'call_code_from_call.expected',F1,'A','Log; Host; Pick; Observed; main_case','фактические читаются первыми; code := Pick\\PickCode(): made 1, seen 7, after 1','20',
 'БАЗА: прогон 3 (run-3223). Перевод (run-3224): выход 0, made 1, seen 7, after 1 = pin ТОЧНО.'),
(G+'call_chosen_target_held.lm3','435a2c0795efe8449b36f8de33470725cb98592f166e724f2497c90ffb73e00e',R,G+'call_chosen_target_held.expected',F1,'A','Log; Host; D; Observed; main_case','цель выбирается до аргументов; args := D\\Flip() меняет ref на C2 — вызов исполняет C1 (first 7, second 0)','20',
 'БАЗА: прогон 3 (run-3223). Перевод (run-3224): выход 0, first 7, second 0 = pin ТОЧНО — удержание выбранной цели воспроизводится.'),
(G+'call_computed_single_ambiguity.lm3','7455f6998d499e27d33ba84e764f4354b805b116189a95678f0bc59896347344',R,G+'call_computed_single_ambiguity.expected',F1,'A','Log; D (P; Mk); Observed; main_case','call(D\\Mk()) — двусмысленность до исполнения аргумента: отказ 3, Mk не запускается (made 0, steps 0, after 0)','20',
 'Негативный: БАЗА 3 = pin (run-3223). Перевод (run-3225): отказ 3 = pin, made 0, steps 0, after 0 = закреплённому состоянию ТОЧНО (аргумент не исполняется ради допуска). КОНТРОЛЬ (-55, run-3226): та же цена с именованным формалом call(code := D\\Mk()) — однозначное чтение: выход 0, made 1, steps 1, after 1; отличается только написанием формы.'),
(G+'call_data_whole.lm3','6864241f5f517d6af9c6e5457481c11d0a1d9dc17d71d5c630149542514d1d91',R,G+'call_data_whole.expected',F1,'B','(попытка в drafts/) Observed; main_case (Self; Code; Data; main)','литеральные объявления читаются на месте, вычисленные — на своей строке; запуски call(Self), call(Data; Code)','20',
 'БАЗА: прогон 4 (run-3223). ПОПЫТКА (правило 48; Self/Code/Data в DATA main_case, запуски сохранены, run-3224): прогон 4 — литеральные/вычисленные поля запускаемых данных не доводят пин. Расхождение. Текст в drafts/.'),
]
count = 0
paths_now = set()
for r in rows:
    p = r.split(chr(9))
    if len(p) > 2 and p[0] and not p[0].startswith('#') and p[0] != 'path':
        paths_now.add(p[0])
for path, sha, R2, exp, F12, cls, areas, q, batch, note in new_cards:
    if path in paths_now:
        continue
    rows.append(chr(9).join([path, sha, R2, exp, F12, cls, areas, q, batch, note]))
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
