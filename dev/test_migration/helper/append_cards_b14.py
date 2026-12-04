import io
NL = chr(10)
T = chr(9)
B = chr(92)
F1 = 'fn/sub/collector - helper, ручной перенос'
F0 = 'fn/sub/collector - опись, текст не готовился'
D = 'selfbuild/tests/dyn/'
Mrg = 'правило 36/27 (merge в теле метода + формы операндов)'
rows = [
(D+'nested_if_data_field.lm2','808cbec1c1c13a15d5201e62dc32cfb1e1250ffcb2de44a0928d3ea37e16b61a','selfbuild/inputs.list + full-suite.tsv:324 (runs, код 7)',D+'nested_if_data_field.expected',F1,'A','OnlyNestedArea; ProbeD3Area','','14',
 'Поле данных (int: k 5) читается внутри вложенного if. БАЗА (run-903 серия): прежний текст исполняется интерпретатором и даёт 7. Перевод (run-903) --exit 7 PASS: OnlyNestedArea (поле из обёртки — правило 3), got 7.'),
(D+'nested_else_data_field.lm2','d0b7d864eb3f149931c3c1d6bf2033250db269d4cf9f1ad97b831cda6bfad974','selfbuild/inputs.list + full-suite.tsv:325 (runs, код 7)',D+'nested_else_data_field.expected',F1,'A','OnlyElseArea; ProbeD3eArea','','14',
 'Поле данных читается в ветви else. БАЗА: прежний текст даёт 7. Перевод (run-903) --exit 7 PASS (формал int: flag первым, поле k после — правило 3; ветви if/else и секция --- сохранены).'),
(D+'named_assign_quoted.lm2','792db6c0361df17ca0fe6706b1dd37166f88fa53d92880458add5535fd97a0fb','selfbuild/inputs.list + full-suite.tsv:223 (runs, код 7)',D+'named_assign_quoted.expected',F1,'A','TstArea','','14',
 'Цитированная голова `a` := 5 как именованный фактический. БАЗА: прежний текст даёт 7. Перевод (run-908) --exit 7 PASS (35 оба вызова; умолчание c 3 сохранено — правило 3).'),
(D+'named_assign_unknown_refused.lm2','abf02ed53e9a855a08279a441def87af486b7cbf340a5ae3937807f5218e01c3','selfbuild/inputs.list + full-suite.tsv:212 (refuses: zz is not an argument of tst)',D+'named_assign_unknown_refused.expected',F1,'A','TstArea','','14',
 'Негативный воспроизведён: именованный фактический с неизвестным формалом отказывает — в моём маршруте ответ 5 на выполнении (run-917 --exit 5 PASS; нативная игла full-suite:212 — маршрут нативного транслятора, код другой — наблюдение). Контроль .control (run-922): tst(a := 5) — exit 7, 35.'),
(D+'named_assign_positional_after_refused.lm2','c50897a9f73bb0fab04658bfa94a2dbee15a9d48ec271480730a248e684d500d','selfbuild/inputs.list + full-suite.tsv:213 (refuses: a positional argument of tst after a named one)',D+'named_assign_positional_after_refused.expected',F1,'A','TstArea','','14',
 'Негативный воспроизведён: позиционный после именованного — ответ 5 (run-917 --exit 5 PASS; нативная игла full-suite:213 — код другой — наблюдение). Контроль .control (run-922): tst(2; a := 1) — exit 7, 21.'),
(D+'named_assign_actuals.lm2','bb81badd28f7092df53c6416b7001ef02ceedcf38ec27d2bafdd1cb066411cc7','selfbuild/inputs.list + full-suite.tsv:211 (runs, код 7)',D+'named_assign_actuals.expected',F1,'A','Calls; AArea; TstArea; NamedLiteralArea; NamedCallArea; ColonCallsArea; ParenCallsArea; PositionalArea; NamedBothArea; CompactArea; MixedOrderArea','','14',
 'Именованные фактические: a := 5 (35), a := a(5) (36, один вызов a), a: 5 и a(5) как вызовы (62), позиционные 45/32, оба именованные 12/21, компактная 35, смешанная 61. БАЗА: 3 (интерпретатор не исполняет прежний текст). Перевод (run-924) --exit 7 PASS — достигнут золотой код 7: весь механизм именованных фактических работает в переводе. Формы a: 5 / a(5) сохранены как AArea' + B + 'a: 5 / AArea' + B + 'a(5).'),
(D+'local_array_binding.lm2','cb8ce7d7ac08ef71123112f5372efd66ffa720d6facf3741f619c54257aa884a','selfbuild/inputs.list + full-suite.tsv:322 (runs, код 7)',D+'local_array_binding.expected',F1,'B','(пример в drafts/) ReadIntArea; ProbeD2Area','','14',
 'Перевод в drafts/ (указание -42: не действующий текст). БАЗА: 3 = черновик 3 (run-934) — интерпретатор не исполняет прежний текст; перевод не расходится. Локальный Array как привязка активации для свободного имени ждёт решения.'),
(D+'local_array_const_index.lm2','e3b751128ffb4b9c65751c7dde47646f69ace7aa17124054c3cc00619eae43f2','selfbuild/inputs.list + full-suite.tsv:330 (runs, код 7)',D+'local_array_const_index.expected',F1,'B','(пример в drafts/) ProbeE1Area','','14',
 'Перевод в drafts/. БАЗА: 3 = черновик 3 (run-934); перевод не расходится. Локальный Array (константный индекс) ждёт решения.'),
(D+'local_array_pointer_read.lm2','7f86cd3deeb3e8332225b2e40290f566b3dce556ed5762b751be75b19d769f23','selfbuild/inputs.list + full-suite.tsv:332 (runs, код 7)',D+'local_array_pointer_read.expected',F1,'B','(пример в drafts/) ProbeE3Area','','14',
 'Перевод в drafts/. БАЗА: 3 = черновик 3 (run-934); перевод не расходится. Чтение сквозь указатель на элемент локального Array ждёт решения.'),
(D+'local_array_store_only.lm2','3f8468e2589f9ee7c54ef05c2db8f7871a6754fbcea15a61c7ddced2de2fa000','selfbuild/inputs.list + full-suite.tsv:333 (runs, код 7)',D+'local_array_store_only.expected',F1,'B','(пример в drafts/) ProbeE4Area','','14',
 'Перевод в drafts/. БАЗА: 3 = черновик 3 (run-934); перевод не расходится. Запись без чтения в локальный Array ждёт решения.'),
(D+'local_array_var_index.lm2','a80e9e9ab6fef72e72be24e645f4646d84dd45a4b2cd69e240ed99a7571aa6f5','selfbuild/inputs.list + full-suite.tsv:331 (runs, код 7)',D+'local_array_var_index.expected',F1,'B','(пример в drafts/) ProbeE2Area','','14',
 'Перевод в drafts/. БАЗА: 3 = черновик 3 (run-934); перевод не расходится. Переменный индекс локального Array ждёт решения.'),
(D+'merge_args_operand.lm2','859272a97703ec5df37e837108e44bbc36a5e0ee120c55f9712257822cda0e0c','selfbuild/inputs.list + full-suite.tsv:232 (runs, код 7)',D+'merge_args_operand.expected',F0,'B','(набросок) TstArea; MArea; Observed',Mrg,'14',
 'Текст не готовился. БАЗА: 3 (интерпретатор не исполняет прежний текст). merge(tst' + B + 'args; (int: a 5)) в теле метода — объявление через merge в CODE (правило 36: Structure в CODE нельзя; правило 27: результат merge явной ссылкой) + операнд-часть args — маршрут не решён. Набросок после решения.'),
(D+'merge_named_field_operand.lm2','6640a7fb1fb7393413477a90a24ede8b3ed98b65a711c572e62f33dbfc1e84d1','selfbuild/inputs.list + full-suite.tsv:216 (runs, код 7)',D+'merge_named_field_operand.expected',F0,'B','(набросок)_areas; Observed',Mrg,'14',
 'Текст не готовился. БАЗА: 3. Тот же маршрут merge в теле (правила 36/27), операнд (int: a 5). Набросок после решения.'),
(D+'merge_args_model_formal_refused.lm2','081f90e97da6c4be49dc5526c3da545eff620332119b6f4a065c9ccd32ea4905','selfbuild/inputs.list + full-suite.tsv:233 (refuses: a formal that is not a number is not lowered as a field of the args part yet)',D+'merge_args_model_formal_refused.expected',F0,'B','(набросок)_areas; Observed',Mrg,'14',
 'Текст не готовился. БАЗА: 3 (интерпретатор не исполняет; нативная игла full-suite:233 — маршрут нативного транслятора). merge-операнд tst' + B + 'args с формалом-Structure — маршрут правила 27/32. Набросок после решения.'),
(D+'merge_args_unfilled_refused.lm2','336ad94f8dee62a06a4af54974d7060b7362443eda3923e0be071e547a8edc52','selfbuild/inputs.list + full-suite.tsv:238 (refuses: a formal with no default that no later operand writes…)',D+'merge_args_unfilled_refused.expected',F0,'B','(набросок)_areas; Observed',Mrg,'14',
 'Текст не готовился. БАЗА: 3. merge(tst' + B + 'args) без заполняющего операнда — маршрут правила 27. Набросок после решения.'),
(D+'merge_args_computed_default_refused.lm2','309c8772879be11042e71ad64e2d10d528b1535f977596d816b3b5590f817a0d','selfbuild/inputs.list + full-suite.tsv:239 (refuses: a formal whose written default is not built…)',D+'merge_args_computed_default_refused.expected',F0,'B','(набросок)_areas; Observed',Mrg,'14',
 'Текст не готовился. БАЗА: 3. Формал с умолчанием-выражением (не строится) в merge-операнде — маршрут правила 27; замечание: умолчания-выражения в вызовах строятся (formal_default_form_refused — история, партия 11). Набросок после решения.'),
(D+'merge_assign_operand_refused.lm2','b9f8b65a730cdfd18b8f72bf2f1c45addd9f6b1673803e374283e6f01e372643','selfbuild/inputs.list + full-suite.tsv:231 (refuses: this merge operand form is not lowered yet)',D+'merge_assign_operand_refused.expected',F0,'B','(набросок)_areas; Observed',Mrg,'14',
 'Текст не готовился. БАЗА: 3. Операнд (zz := int: 5) — := ничего не объявляет — маршрут правила 27/11. Набросок после решения.'),
(D+'merge_named_field_refused.lm2','97f8db6d0eaa45d282db614a2b7b9bcd9974ccf6ed5c3bdd21689015bfcd4934','selfbuild/inputs.list + full-suite.tsv:272 (refuses: this merge operand form is not lowered yet)',D+'merge_named_field_refused.expected',F0,'B','(набросок)_areas; Observed',Mrg,'14',
 'Текст не готовился. БАЗА: 3. Операнд (a: int: 5) — имя первым объявляет Structure — маршрут правила 27/9. Набросок после решения.'),
(D+'named_actuals_selected.lm2','673231dfcee64b8660d5960404de8e3a407096a05133a790c25f6db93ce6e7e3','selfbuild/inputs.list + full-suite.tsv:170 (runs, код 7)',D+'named_actuals_selected.expected',F0,'B','(набросок)_areas; Observed','правило 32 (слоты-вызываемые Mixed\\f и формал-вызываемый)','14',
 'Текст не готовился. БАЗА: build answered 2. Срезы 294/297/298: места-вызываемые с записью fns (Mixed\\f держит gm) и формал-вызываемый — маршрут правила 32; именованные фактические по выбранному вызываемому наблюдаются через них. Набросок после приёмки пути сигнатур.'),
(D+'launch_data_root_free.lm2','03f482ddb98368da8ce6a31831ae97f666d535fc5135114810555c10761250dc','selfbuild/inputs.list + full-suite.tsv:345 (runs, код 7)',D+'launch_data_root_free.expected',F0,'B','(набросок) D; CArea; RunArea; Observed','правило 30 (call(D C))','14',
 'Текст не готовился. БАЗА: 3. Запуск call(D C), тело C читает свободное v из данных D — двухоперандный call (правило 30, B-список). Набросок после решения о call.'),
]
with io.open('cards.tsv', 'a', encoding='utf-8', newline='') as f:
    for r in rows:
        f.write(T.join(r) + NL)
print('appended', len(rows))
import collections
rows2 = [r for r in io.open('cards.tsv', encoding='utf-8').read().splitlines() if r and not r.startswith('#')]
n = 0
for r in rows2:
    p = r.split(chr(9))
    if len(p) > 8 and p[8] == '14':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '14')
print('batch 14 rows:', n, 'tally:', dict(c))
