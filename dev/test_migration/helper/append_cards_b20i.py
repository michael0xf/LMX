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
new_cards = [
(G+'known_assignment.lm3','3cd7d97d1985c2b83c29a77de3a85a6ae0184624301177f67c7fd3208d2f890a',R,G+'known_assignment.expected',F1,'B','(попытки в drafts/) Observed; CheckpointArea; main_case; TickArea; LocalArea; BumpArea; ChangeArea; CleanArea; DirtyArea',':= как обычный оператор графа: корневые места, ссылки, запуск Data Code, data\\x пути, for/finally','20',
 'БАЗА строится, прогон 4 (run-3110). ПОПЫТКИ (правило 48, полный перенос: run-3111, вариант с data\\-путями в Code: run-3112): обе строятся ДО КОНЦА, прогон отвечает 5 на запуске call(Data; Code) с обоими именами в DATA main_case. Граница: запуск call(C) с ОДНИМ именем в DATA исполняется (c01–c08), запуск с двумя именами — нет. До запуска всё верно (Box\\value 9 = root 7 + 2). Тексты в drafts/ (.rule48, .rule48b).'),
(G+'known_assignment_method.lm3','86b0590e723df8873664366307e4262da573a16024438aad1ceae58ff7fd38d2',R,G+'known_assignment_method.expected',F1,'A','TickArea; (корень)','присвоение результата вызова в СОБСТВЕННОЕ имя функции tick := tick()','20',
 'Негативный: БАЗА 4 = черновик 4 (run-3113/3114) — запись в имя-код отказывает 4 (:=: (TickArea \\ tick) ...). КОНТРОЛЬ (-55, run-3116): тот же вызов в свежее имя r — выход 0; отличается только именем места записи.'),
(G+'known_assignment_unknown.lm3','ab0e2b185f5a135515bb0a51df7117791f55e5df3feaa79f0e07460ed63f39d1',R,G+'known_assignment_unknown.expected',F1,'A','TickArea; (корень)','запись в имя без места missing := tick() — отказ 3','20',
 'Негативный: БАЗА 3 = черновик 3 (run-3113/3115) — у missing нет места. КОНТРОЛЬ (-55, run-3114): имя объявлено (int: missing 0) — тот же вызов, выход 0; отличается только объявлением имени.'),
(G+'known_assignment_path_missing.lm3','c6b86af435638f2e427be7fb4dcc1a7400eb6b5bb38fe5a9a19695d42fbe9f2c',R,G+'known_assignment_path_missing.expected',F1,'A','TickArea; main_case (Box; main)','запись сквозь отсутствующий путь Box\\missing := tick() — отказ 3','20',
 'Негативный: БАЗА 3 = черновик 3 (run-3113/3115) — пути Box\\missing нет. КОНТРОЛЬ (-55, run-3114): запись в существующее поле Box\\value — выход 0, value 5 в финальном графе; отличается только существованием поля.'),
(G+'known_assignment_selected.lm3','0bc34d88e16ad737cc503af507bbf915f432bbcb2a754cc633333cd5903b5a6c',R,G+'known_assignment_selected.expected',F1,'B','(попытка в drafts/) main_case (CodeData; Code; Data; main)','запуск получает Data без y: имя y неизвестно — свидетель pinned 3','20',
 'БАЗА: прогон 5 (run-3113). ПОПЫТКА (правило 48, CodeData/Code/Data в DATA main_case, call(Data; Code) сохранён; run-3114): прогон 5 — запуск с двумя именами сам отказывает 5 (см. known_assignment), до неизвестности y не доходит. Свидетель pinned 3 не воспроизведён. Текст в drafts/.'),
(G+'known_data_ambiguous.lm3','b3d707a8a4e8da6be6c20f3f4432747809902a69a3c6e4cfaf22f5f58da79366',R,G+'known_data_ambiguous.expected',F1,'B','(история, без переписывания) AArea; BArea; Calls (корень, оригинал)','Calls держит две ссылки по имени pick (a и b); Calls\\pick(10) — неоднозначность','20',
 'ИСТОРИЯ по -61/-65: свидетельство — неоднозначность выбора между двумя одноимёнными ссылками. БАЗА (run-3117): ответ 3 = отказ неоднозначности. Переписывание по -61 не делается.'),
(G+'known_data_construction.lm3','327c74fdc8b2c4c5d7401c0d45c7d3fe6fc663a7042766b6bdbd94e0e2e722e3',R,G+'known_data_construction.expected',F1,'B','(проба в drafts/) Observed; KdA; KdB; main_case (kd_functions_Calls; main)','композит известной ссылки: functions/nested/identity/mutable/cold/free/method_data/data_name/pending/header/copied_code','20',
 'БАЗА: прогон 3 (run-3117; пин — успешный граф). ПРОБА первой секции (правило 48, run-3121): выход 0, [0]pick/[1]pick по индексам работают — 11/12 верно. Полный перенос не завершён: секции identity/mutable/deferred соответствуют строкам, чьи переводы в маршруте отказывают (см. known_data_identity_twice, known_data_mutable_alias, known_data_deferred). Проба в drafts/ (.rule48-probe).'),
(G+'known_data_deferred.lm3','55d91692c88796ad9769a52d6fadd88a93232017b7c78e4eedb29ac344514678',R,G+'known_data_deferred.expected',F1,'B','(попытки в drafts/) Observed; FactoryArea; Box; main_case','отложенное поле @: pick factory() исполняется однажды при чтении по пути','20',
 'БАЗА ЖИВА (run-3117): выход 0, граф после = .expected ТОЧНО — но неизменённый прежний текст не перенос (-65). ПОПЫТКИ (правило 48): Box в корне (run-3118) и Box в DATA main_case (run-3119) — обе: чтение отложенного поля по пути отвечает 3. Механика не воспроизведена. Тексты в drafts/ (.rule48, .rule48b).'),
(G+'known_data_formal_mask.lm3','c40f53412d468d130bbc1a46513848f868c5840c7b8d1fdf218e4dbc70a00724',R,G+'known_data_formal_mask.expected',F1,'B','(попытка в drafts/) AArea; UseArea','формал int: a маскирует функцию a; @: pick a берёт формал — отказ 4','20',
 'БАЗА: прогон 4 (run-3117). ПОПЫТКА (правило 48): перевод строится (код см. drafts). КОНТРОЛЬ невозможен: и контроль (формал переименован в v) отвечает 3 (run-3118) — ссылка @: pick a на функцию внутри тела fn сама не разрешается в маршруте. Без проходящего контроля — B с кодом 4 (-55). Текст в drafts/.'),
(G+'known_data_identity_twice.lm3','71b0fe583daf133d154b5ba989e9f05bd4935aedb7951311547e820e1ac98e44',R,G+'known_data_identity_twice.expected',F1,'B','(попытка в drafts/) Observed; FArea; main_case (Hold; main)','Hold держит p и q на одну f: тождество экземпляра (пин: bare1 1, held1 3, bare2 2, held2 4)','20',
 'БАЗА ЖИВА (run-3117): выход 0, НО значения расходятся с пином: bare1 1, held1 1, bare2 2, held2 2 (свежий экземпляр на ссылку). ПОПЫТКА (правило 48, run-3120): выход 0, Observed: 1, 2, 3, 4 (ОДИН общий счётчик). Пин 1, 3, 2, 4 не воспроизведён никем из трёх. Текст в drafts/.'),
(G+'known_data_mutable_alias.lm3','c4456750a0a94c148270d965429424db43f6211011ebe10be591f587a5fb183d',R,G+'known_data_mutable_alias.expected',F1,'B','(попытки в drafts/) Observed; AArea; Calls / main_case','цепь ссылок first -> last -> a; вызов по цепи после переприсвоения: seen 11','20',
 'БАЗА ЖИВА (run-3117): выход 0, граф после = .expected ТОЧНО — но неизменённый прежний текст не перенос (-65). ПОПЫТКИ (правило 48): Calls в корне (run-3118) и Calls в DATA main_case (run-3119) — обе: вызов по цепи ссылок отвечает 3. Цепь (ссылка на ссылку) не воспроизведена. Тексты в drafts/ (.rule48, .rule48b).'),
(G+'known_data_own_mask.lm3','80c21ba78d9dd99b5f09e6d94bbb0cc468078df7e69f731c16a253b121cc89f3',R,G+'known_data_own_mask.expected',F1,'B','(попытка в drafts/) AArea; UseArea','собственное поле int: a 7 маскирует функцию a; @: pick a берёт поле — отказ 4','20',
 'БАЗА: прогон 4 (run-3117). ПОПЫТКА (правило 48): перевод строится (код см. drafts). КОНТРОЛЬ невозможен: контроль (поле v) отвечает 3 (run-3118) — та же причина, что в known_data_formal_mask. Без проходящего контроля — B с кодом 4 (-55). Текст в drafts/.'),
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
