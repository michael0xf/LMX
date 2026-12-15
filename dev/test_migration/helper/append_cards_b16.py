import io
NL = chr(10)
T = chr(9)
B = chr(92)
F1 = 'fn/sub/collector - helper, ручной перенос'
F0 = 'fn/sub/collector - опись, текст не готовился'
D = 'selfbuild/tests/dyn/'
R30 = 'правило 30 (call с данными / запуск Structure)'
rows = [
(D+'root_data_path.lm2','d6edd1ed6371a27320e987a863533e656c71048d9093775a57de59acf3071942','selfbuild/inputs.list + full-suite.tsv:351 (runs, код 7)',D+'root_data_path.expected',F1,'B','PeekArea','путь data корня (правила 16/26/31)','16',
 'Перевод (run-1125) --exit 3 PASS: БАЗА 3 = черновик 3 — интерпретатор не исполняет прежний текст; перевод не расходится. data' + B + '[0]raising на корне и node' + B + '[0]raising в fn ждут решения (путь к данным корня).'),
(D+'typed_value_write.lm2','25b8710c4cc6c4bfc75ee44739362e39bb2bd1d2b74cf0a2db14087fc73540c1','selfbuild/inputs.list + full-suite.tsv:273 (runs, код 7)',D+'typed_value_write.expected',F1,'B','ByNameArea; ByReferenceArea; Holder','','16',
 'Перевод (run-1125) --exit 3 PASS: БАЗА 3 = черновик 3; перевод не расходится. Типизированная запись int: 6 по имени/пути/индексу/ссылке ждёт решения (родственник assign_typed_known — база 4).'),
(D+'receiver_literal_unrepresentable_refused.lm2','62c5b01ae2511b94e75ddc0f90eb77c12bb63462f71879aa2b2c94ec3377670d','selfbuild/inputs.list + full-suite.tsv:281 (refuses: literal not representable as int)',D+'receiver_literal_unrepresentable_refused.expected',F1,'B','(пример в drafts/) FArea','','16',
 'Перевод в drafts/. RUN (run-1124): отказ НЕ воспроизведён — непредставимый литерал прошёл, f() вернула 7, выход 7. Нативная игла (281) — маршрут нативного транслятора; в моём маршруте поведение иное — история лимита по образцу п.5 / наблюдение.'),
(D+'struct_call_selected.lm2','a336aee76305aa5ba65d0c8c2317d1567255ac2a883dc640ca34e9b6d352c654','selfbuild/inputs.list + full-suite.tsv:98 (runs, код 7)',D+'struct_call_selected.expected',F0,'B','(набросок)_areas; Observed',R30,'16',
 'Текст не готовился. БАЗА: 3. call: First — запуск Structure со скрытыми входами из фактических invoke (first_key…) — запуск с данными (правило 30/18). Набросок после решения.'),
(D+'struct_call_throws.lm2','1bd16341777919b010fc49ece3ccfe20b2fc5d390201a3066a3dbbe4ffce435f','selfbuild/inputs.list + full-suite.tsv:99 (runs, код 7)',D+'struct_call_throws.expected',F0,'B','(набросок)_areas; Observed',R30 + ' + throws','16',
 'Текст не готовился. БАЗА: 5. call + throws/catch — маршрут родственен call_throws_obligation (расхождение, drafts). Набросок после решения.'),
(D+'split_formal_data.lm2','e6f3502a68d3b083b7d1266bcf7cfe825287f5d46cda9981d5cdeebd234fe086','selfbuild/inputs.list + full-suite.tsv:101 (runs, код 7)',D+'split_formal_data.expected',F0,'B','(набросок)_areas; Observed',R30,'16',
 'Текст не готовился. БАЗА: 3. call(d S) — запуск кода S над данными формала — правило 30/18. Набросок после решения.'),
(D+'split_selected_code.lm2','55152f7ec731d77898a0496d60a5fcacee20e62a7f4bc71ffceb2c6a807fb8c7','selfbuild/inputs.list + full-suite.tsv:102 (runs, код 7)',D+'split_selected_code.expected',F0,'B','(набросок)_areas; Observed',R30 + ' + правило 32 (@: target First)','16',
 'Текст не готовился. БАЗА: 3. call(D target) с перезаписью target — запуск + слот-вызываемый. Набросок после решения.'),
(D+'split_copy_bound_data.lm2','4360163519afc8d982d24136e29c10210a08d4d85d5de9015d1e9926cae012ea','selfbuild/inputs.list + full-suite.tsv:103 (runs, код 7)',D+'split_copy_bound_data.expected',F0,'B','(набросок)_areas; Observed',R30 + ' + правила 32/35 (Copy: merge: A)','16',
 'Текст не готовился. БАЗА: 3. Вложенный запуск + merge-копия кода A — правила 30/32/35/18. Набросок после решения.'),
(D+'typed_shift_guards.lm2','61bdadc5b88d47efefa690af7affaf13f1f7d019426e16b16c25f760148f81c6','selfbuild/inputs.list + full-suite.tsv:109 (runs, код 7)',D+'typed_shift_guards.expected',F0,'B','(набросок)_areas; Observed','сдвиговые операции типизированных операндов','16',
 'Текст не готовился. БАЗА: 5. << >> над типизированными значениями (unsigned/int/size_t) — тот же предоперационный контроль, что у свободных операндов. Текст в очереди (родственник free_machine_ops).'),
(D+'source_occurrences.lm2','edc141114d3c1978be25612fd61908678e3ddb4317fbbef79b0e423f1c83cd24','selfbuild/inputs.list + full-suite.tsv:124 (runs, код 7)',D+'source_occurrences.expected',F0,'B','(набросок)_areas; Observed','вхождения имён (35 форм) — очередь base-first','16',
 'Текст не готовился. БАЗА: 3. Вхождения имён исходника (35 форм) — большой перенос в очереди. Набросок после решений.'),
(D+'structure_path_write.lm2','db81a3a12ee8d34c0ccd761af16cc356ca4d2967ea004a35476488ec613894b5','selfbuild/inputs.list + full-suite.tsv:126 (runs, код 7)',D+'structure_path_write.expected',F0,'B','(набросок)_areas; Observed','запись по пути Structure — очередь base-first','16',
 'Текст не готовился. БАЗА: 3. Записи по путям Structure — перенос в очереди (родственник place_write_form).'),
(D+'structure_slot_write.lm2','f28ae09bb6325c242edfcf84708f936a025613f5cc95fd80052d62373edffded','selfbuild/inputs.list + full-suite.tsv:127 (runs, код 7)',D+'structure_slot_write.expected',F0,'B','(набросок)_areas; Observed','запись слотов Structure (36 форм) — очередь base-first','16',
 'Текст не готовился. БАЗА: 3. Слоты Structure (36 форм) — большой перенос в очереди.'),
(D+'root_block_declaration.lm2','be427b36c4df477625e85b20eb633ab5810bab9d883ba5dbc0cb2788271f997d','selfbuild/inputs.list + full-suite.tsv:128 (runs, код 7)',D+'root_block_declaration.expected',F0,'B','(набросок)_areas; Observed','правило 32 (запись Structure в слот + satisfies)','16',
 'Текст не готовился. БАЗА: 3. UsedRoot := NoU — запись Structure в слот с satisfies-отказом (слоты/перезапись) + объявление во вложенном блоке корня (правило 44). Набросок после решения о слотах.'),
(D+'root_pointer_index.lm2','da089f6d3359e0891f67fc1c50f2472a2ed80b636ccfe696bd2c93d1861f6e55','selfbuild/inputs.list + full-suite.tsv:156 (runs, код 7)',D+'root_pointer_index.expected',F0,'B','(набросок)_areas; Observed','индекс машинного указателя (срезы 287/288/410)','16',
 'Текст не готовился. БАЗА: 4. Индекс указателя L3-места ( machine pointer, смещения без проверок с 410) — маршрут указателей. Набросок после решения.'),
(D+'sub_parts.lm2','026ede0947fc9d34bf2d0715f7c9de6bb791474c7f656654420c89ddc2a8e26b','selfbuild/inputs.list + full-suite.tsv:157 (runs, код 7)',D+'sub_parts.expected',F0,'B','(набросок)_areas; Observed','собственные поля sub (правила 16/18 пути)','16',
 'Текст не готовился. БАЗА: 3. sub с собственным полем (срез 285): w в данных sub — явные пути (правило 16), node' + B + 'seen — Observed (правило 25). Текст в очереди.'),
(D+'receiver_check_statement.lm2','f455d1e41ad93cf6195d1a2fe39a083e455a26de4c4319166594c85716715651','selfbuild/inputs.list + full-suite.tsv:279 (runs, код 7)',D+'receiver_check_statement.expected',F0,'B','(набросок)_areas; Observed','приёмник-проверка как оператор (M9 шаг 4)','16',
 'Текст не готовился. БАЗА: 3. int: 5 / char: ' + chr(39) + 'a' + chr(39) + ' как операторы-проверки значений — родственник typed_value_write (base-equal 3). Текст в очереди.'),
(D+'receiver_literal_range.lm2','410d3248e70b4798ab05fa8c6696cf3d0ea0b183de28562f151114073926c590','selfbuild/inputs.list + full-suite.tsv:280 (runs, код 7)',D+'receiver_literal_range.expected',F0,'B','(набросок)_areas; Observed','приём литерала другого типа (convert)','16',
 'Текст не готовился. БАЗА: 81 (программа дошла до конца, условия не сошлись). i := int: 54554878477838734 с convert-catch — родственник typed_value_write. Текст в очереди.'),
(D+'struct_formal_launch.lm2','2333791442312acd1bbce7a18071013fb76c738806c802970f5683838fd69884','selfbuild/inputs.list + full-suite.tsv:335 (runs, код 7)',D+'struct_formal_launch.expected',F0,'B','(набросок)_areas; Observed',R30,'16',
 'Текст не готовился. БАЗА: 3. Запуск с формалом-Structure — правило 30/18. Набросок после решения.'),
(D+'struct_formal_static.lm2','1eb6dc185fb7e758e5cae5abf34c466256a46265a0f98f46a00d60d3086dc3bb','selfbuild/inputs.list + full-suite.tsv:336 (runs, код 7)',D+'struct_formal_static.expected',F0,'B','(набросок)_areas; Observed',R30,'16',
 'Текст не готовился. БАЗА: 3. Тот же маршрут. Набросок после решения.'),
(D+'types_codes.lm2','2a89064d9ca6c434ecae25712a81e5f62ccad1e6efe0493c93c36df2cd3ffc09','selfbuild/inputs.list + full-suite.tsv:302 (machine, вход 7, ty_codes_check)',D+'types_codes.expected',F0,'B','(набросок)_areas; Observed','machine (ty_codes_check)','16',
 'Текст не готовился. machine-режим (ty_codes_check): коды типов. Набросок не составляется до решения о машинных самопроверках.'),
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
    if len(p) > 8 and p[8] == '16':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '16')
print('batch 16 rows:', n, 'tally:', dict(c))
