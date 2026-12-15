import io
NL = chr(10)
T = chr(9)
F1 = 'fn/sub/collector - helper, ручной перенос'
F0 = 'fn/sub/collector - опись, текст не готовился'
D = 'selfbuild/tests/dyn/'
rows = [
(D+'nested_while_data_field.lm2','64956ee5551de7d6b764471cc09b90a1bd5b21c412d6ba955e8180630a85727a','selfbuild/inputs.list + full-suite.tsv:326 (runs, код 7)',D+'nested_while_data_field.expected',F1,'A','OnlyWhileArea; ProbeD3wArea','','15',
 'Поле данных читается в теле while (один оборот). БАЗА: прежний текст жив, даёт 7. Перевод (run-1027) --exit 7 PASS (поле k из обёртки — правило 3; while сохранён).'),
(D+'nested_until_data_field.lm2','92eef3c349c09b1c0c9e487c15b28e439fe2863139a132c6db538e60d00c27a9','selfbuild/inputs.list + full-suite.tsv:327 (runs, код 7)',D+'nested_until_data_field.expected',F1,'A','OnlyUntilArea; ProbeD3uArea','','15',
 'Поле данных читается в анонимном блоке с until. БАЗА: жива, 7. Перевод (run-1027) --exit 7 PASS (секция ---/until: 1 сохранены).'),
(D+'p0_groups.lm2','f6b28f58853f1acd37e1957eda7dbd85d942f3dbbf42a3d8c29b89326693db78','selfbuild/inputs.list + full-suite.tsv:197 (runs, код 7)',D+'p0_groups.expected',F1,'A','AddFieldsArea; RunArea','','15',
 'Группы выражений как один фактический: add_fields((2 3)) = 5, add_fields((operand) 3) = 5. БАЗА: жива, 7. Перевод (run-1027) --exit 7 PASS (группы сохранены как написано).'),
(D+'own_graph_reference_place.lm2','a4eac3de7c4d6b08d74a677bf0503020e0340351ac8e40172e11ad21eb45a21f','selfbuild/inputs.list + full-suite.tsv:93 (runs, код 7)',D+'own_graph_reference_place.expected',F1,'B','(пример в drafts/) Point; First; Second; Third; FreeReadArea; AliasReadArea; GivingArea; RunArea; UninitializedArea; AllArea','','15',
 'Перевод в drafts/. БАЗА: 3, черновик (run-1032): 5 — перевод РАСХОДИТСЯ с базой (указание -41, п.1); причина не установлена (активационная Graph-ссылка, @/\\deref, формал int@:).'),
(D+'public_pointer_names.lm2','0e89507df32a59d9a324caff7d602abe738b8055a89f2ad7bbd2dd416f0c7e50','selfbuild/inputs.list + full-suite.tsv:290 (runs, код 7)',D+'public_pointer_names.expected',F0,'B','(набросок)_areas; Observed','правило 33 (тройные C-указатели @@@:)','15',
 'Текст не готовился. БАЗА: 5 (интерпретатор не исполняет прежний текст). Объявленное примитивное имя даёт C-написание указателя (@@@: p double) — маршрут правила 33. Набросок после решения.'),
(D+'public_scalar_calls.lm2','f2f08e784870435db25ff796a91fc26fdb70ec85cc43a7b3082939d38457b113','selfbuild/inputs.list + full-suite.tsv:291 (runs, код 7)',D+'public_scalar_calls.expected',F0,'B','(набросок)_areas; Observed','правило 33 (include + c.strtod/snprintf/malloc)','15',
 'Текст не готовился. БАЗА: 4. Точность double через границу C (include, c.* — правило 33). Набросок после решения.'),
(D+'map_chain.lm2','67d982f50e0d7794172939bc6eca50979cd9659dbb06027a32f01f9c9d87db69','selfbuild/inputs.list + full-suite.tsv:125 (runs, код 7)',D+'map_chain.expected',F0,'B','(набросок)_areas; Observed','маршрут Model-композиции (срезы 276/277) не определён','15',
 'Текст не готовился. БАЗА: 3. Пара под отображаемым держателем составляется через средний Model; используемое ребро — неявный satisfies — маршрут отображений/Model не определён правилами 1-46. Набросок после решения.'),
(D+'place_map.lm2','289447ff1d37f6393dd7307841adf340e8b0e625750f3e7f3f6f7b2092dd1d53','selfbuild/inputs.list + full-suite.tsv:123 (runs, код 7)',D+'place_map.expected',F0,'B','(набросок)_areas; Observed','маршрут Model-композиции','15',
 'Текст не готовился. БАЗА: 3. Тот же маршрут отображений (place_map). Набросок после решения.'),
(D+'numeric_unavailable_norow.lm2','25c551edd727dd851e93e7c7b6548eb8c09de26153786cffd5e399e3b0e84473','selfbuild/inputs.list + full-suite.tsv:179 (runs, код 7)',D+'numeric_unavailable_norow.expected',F0,'B','(набросок)_areas; Observed','числовой приём недоступным маршрутом (срезы 289/297/299)','15',
 'Текст не готовился. БАЗА: 3. Достигнутый приём — неявный convert без строки преобразователя. Текст в очереди (родственник index_numeric_* — base-equal 3).'),
(D+'numeric_unavailable_route.lm2','804a1b0e9c6e7d70c94e6881d8079f590e3265f0fb2cac82f3f5bf8c91002210','selfbuild/inputs.list + full-suite.tsv:177 (runs, код 7)',D+'numeric_unavailable_route.expected',F0,'B','(набросок)_areas; Observed','числовой приём недоступным маршрутом','15',
 'Текст не готовился. БАЗА: 3. Тот же маршрут. Текст в очереди.'),
(D+'occurrence_node_refused.lm2','93dd51ae02286a3e940e7571538186f814c212ee5ab9b27c85bcb2684caf75c6','selfbuild/inputs.list + full-suite.tsv:135 (refuses: this name has two or more root heads)',D+'occurrence_node_refused.expected',F0,'B','(набросок)_areas; Observed','механизм заменён: правило 29 (затенение) / правило 31 (индекс)','15',
 'Текст не готовился. БАЗА: 3 (интерпретатор отвечает 3 на прежнем тексте). Две головы hits на корне: прежний отказ неоднозначности заменён затенением (правило 29: вторая объявление выигрывает) и явным индексом [0]hits/[1]hits (правило 31); нативная игла full-suite:135 недоступна. Набросок: наблюдение затенения и индекса — два отдельных теста после решения.'),
(D+'part_root_hidden.lm2','48700838ff8a861bb1d767f15e0d44cd27a1294b75872a2cee69980b63fffce9','selfbuild/inputs.list + full-suite.tsv:151 (runs, код 7, часть dyn/part_root_hidden_part.lm2)',D+'part_root_hidden.expected',F0,'B','(набросок)_areas; Observed','многофайловая строка (PARTS)','15',
 'Текст не готовился. Строка исполняет файл С ЧАСТЬЮ part_root_hidden_part (PARTS) — свойство пары my средства не воспроизводят (прецедент declaration_site, -41). Набросок после решения о PARTS.'),
(D+'part_root_hidden_part.lm2','cd46bc4f8411cb7a7622a5d2ecb562b5e544dfc522a82e4c4bfa0ba0d8290abb','selfbuild/inputs.list (часть suite-строки 151)',D+'part_root_hidden_part.expected',F0,'B','(набросок)_areas; Observed','многофайловая строка (PARTS)','15',
 'Текст не готовился. Часть пары part_root_hidden. Набросок после решения о PARTS.'),
(D+'place_write_form.lm2','8a8abb617417c9ae902d2a3622691cdef88bdcb9de51c33622c2bda6d6fc20a8','selfbuild/inputs.list + full-suite.tsv:152 (runs, код 7)',D+'place_write_form.expected',F0,'B','(набросок)_areas; Observed','формы записи мест (26 форм) — очередь base-first','15',
 'Текст не готовился. БАЗА: 3 (интерпретатор не исполняет прежний текст). Формы записи в места (26 форм) — большой перенос в очереди; после решений о соответствующих уровнях.'),
(D+'place_write_signature_refused.lm2','b3d2bef58387e1a6cffabb0870d30fad3246182e4d4e527c3036b82cb14703e4','selfbuild/inputs.list + full-suite.tsv:154 (refuses: method pointer assignment has incompatible signature)',D+'place_write_signature_refused.expected',F0,'B','(набросок)_areas; Observed','правило 32 (запись в слот-вызываемый Holder\\f)','15',
 'Текст не готовился. @: Holder\\f takes — запись в поле-вызываемое Structure через путь: слот-вызываемый (правило 32). Нативная игла full-suite:154. Набросок после приёмки пути сигнатур.'),
(D+'place_write_struct_refused.lm2','c88ce95f9eaa6bbd17b846b491a88c927260fef56f480d9699aa02d02ecf2b88','selfbuild/inputs.list + full-suite.tsv:155 (refuses: cannot assign a non-callable reference to a method pointer)',D+'place_write_struct_refused.expected',F0,'B','(набросок)_areas; Observed','правило 32 (запись в слот-вызываемый)','15',
 'Текст не готовился. @: Holder\\f Other — Structure без вызываемой части в слот-вызываемое (правило 32). Нативная игла full-suite:155. Набросок после приёмки пути сигнатур.'),
(D+'public_scalar_active.lm2','569172095cd02bba8b0234564d50b6073b797ca14c78ced181269d8dced96b93','selfbuild/inputs.list + full-suite.tsv:289 (machine, вход 7, ps_active_check, часть dyn/public_scalar_table.lm2)',D+'public_scalar_active.expected',F0,'B','(набросок)_areas; Observed','machine + PARTS (public_scalar_table)','15',
 'Текст не готовился. machine-режим (ps_active_check) С ЧАСТЬЮ public_scalar_table. Набросок не составляется до решения о машинных самопроверках.'),
(D+'public_scalar_resolver.lm2','bbd7025ba2aaf8cb4a47579c6dbbf156f6168c458f6cdfbf7ceb219fc3ab0a9b','selfbuild/inputs.list + full-suite.tsv:288 (machine, вход 7, ps_check)',D+'public_scalar_resolver.expected',F0,'B','(набросок)_areas; Observed','machine (ps_check)','15',
 'Текст не готовился. machine-режим (ps_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'native_descriptor_storage.lm2','7c8be28ec0ff2e03dd6359391caff393952e2203ff00d1495fd1873d6a403336','selfbuild/inputs.list + full-suite.tsv:316 (machine, вход 7, nd_storage_check)',D+'native_descriptor_storage.expected',F0,'B','(набросок)_areas; Observed','machine (nd_storage_check)','15',
 'Текст не готовился. machine-режим (nd_storage_check): хранение нативных дескрипторов. Набросок не составляется до решения о машинных самопроверках.'),
(D+'quoted_colon_head_limit.lm2','2be3462b76119b6bfaa46d5ffff2c6d99b36daaf7d6beb719841209b3dda4f0e','selfbuild/inputs.list + full-suite.tsv:227 (refuses: unsupported body)',D+'quoted_colon_head_limit.expected',F1,'B','(пример в drafts/) FArea','','15',
 'Перевод в drafts/. RUN (run-1075): ответ 8 — цитированная голова с двоеточием ведёт себя как форма colon (не нормализуется в :=, в отличие от `x` := 5 — партия 14, история). Нативная игла «unsupported body» (227) — маршрут нативного транслятора, недоступен (указание -39); расхождение — наблюдение. История лимита — по образцу п.5.'),
(D+'place_struct_root_input.lm2','98c6458ea0ed3e14107a7106f2e4f2c2333d92f15efd6c0b751b06d0164fab15','selfbuild/inputs.list + full-suite.tsv:344 (runs, код 7)',D+'place_struct_root_input.expected',F0,'B','(набросок)_areas; Observed','правило 32 (слоты-вызываемые Places4\\f)','15',
 'Текст не готовился. БАЗА: 3. Structure в месте-вызываемом и вызов через неё (S() = call(S S)) — слоты-вызываемые (правило 32) + call с двумя операндами (правило 30). Набросок после решений.'),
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
    if len(p) > 8 and p[8] == '15':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '15')
print('batch 15 rows:', n, 'tally:', dict(c))
