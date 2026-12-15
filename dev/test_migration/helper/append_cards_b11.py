import io
NL = chr(10)
T = chr(9)
F0 = 'fn/sub/collector - опись, текст не готовился'
F1 = 'fn/sub/collector - helper, ручной перенос (черновик в drafts/)'
D = 'selfbuild/tests/dyn/'
COL = 'a form with a colon declares and writes no known place: assign with :='
RCV = 'a receiver applied to a value declares no place, and a Structure declared with it inside is not lowered yet'
rows = [
(D+'colon_known_path_refused.lm2','64eb5a44bfe184c101275522810f083fdceee611cc3ed79034711a333ed7c163','selfbuild/inputs.list + full-suite.tsv:252 (refuses: ' + COL + ')',D+'colon_known_path_refused.expected',F1,'B','(пример в drafts/) P; RunArea','','11',
 'Перенос в drafts/. RUN (run-379): графовый маршрут принимает P\\f: 2 и отвечает 8 на выполнении. Нативная игла (full-suite:252) — проверка нативного транслятора, маршрут недоступен (указание -39); расхождение — наблюдение.'),
(D+'comma_boundary.lm2','920fe1c9a890ea0c718b4454d0520002510ccd59a7ddf07463398c96557260d2','selfbuild/inputs.list + full-suite.tsv:145 (runs, вход 7)',D+'comma_boundary.expected',F0,'B','(набросок)_areas фактических; Observed','','11',
 'Текст не готовился. Разделитель заканчивает операнд, пробел не: @: p Box \\Inner — путь при любом пробеле, @: p Inner, \\q — требование и разыменование, add(x, \\px) — два фактических. Машинный вход 7 (правило 22). Набросок после решения о входе.'),
(D+'common_numeric_array.lm2','0d4b334bcb342389d4588a4a89d12dbcbe96925fef6ea3771a2741bdcddd9405','selfbuild/inputs.list + full-suite.tsv:296 (runs, вход 7)',D+'common_numeric_array.expected',F0,'B','(набросок) CnArrayRhsArea; CnArrayStoreArea; Observed','','11',
 'Текст не готовился. Готовый ULONG переживает Array-хранение и чтение; правая часть вычисляется один раз; массивы []: ulong / []: int. Машинный вход 7 (правило 22). Набросок после решения о входе.'),
(D+'common_numeric_value.lm2','29b093ec604993d53a0954349b41421912ad8a9b7ca9dec7a34b533636db65fe','selfbuild/inputs.list + full-suite.tsv:295 (machine, вход 7, cn_values)',D+'common_numeric_value.expected',F0,'B','(набросок) CnValuesArea; Observed','','11',
 'Текст не готовился. Готовые значения переживают условия, арифметику, материализацию; SIZE_MAX отличим от -1 до выбора принимающего типа. Machine-режим с predef арены (C-ABI ядра). Набросок не составляется до решения о машинных самопроверках.'),
(D+'composed_declares_structure.lm2','b47c0784a33966da6082c1099d6781cc3f7682c2fb29e38e5242a3465cae15af','selfbuild/inputs.list + full-suite.tsv:265 (runs, вход 7)',D+'composed_declares_structure.expected',F0,'B','(набросок)_areas с составными объявлениями; Observed','','11',
 'Текст не готовился. Составная форма holder: int: time объявляет Structure holder с полем time (timeout\\ms\\time = 500); в корне, в теле Structure и в теле метода. Машинный вход 7 (правило 22). Набросок после решения о входе.'),
(D+'composed_known_refused.lm2','2b98ddda39aae68e706b5ce593182624d260a2664ab27502ed467bb07dfe61b6','selfbuild/inputs.list + full-suite.tsv:270 (refuses: ' + COL + ')',D+'composed_known_refused.expected',F1,'B','(пример в drafts/) FArea','','11',
 'Перенос в drafts/. RUN (run-380): графовый маршрут принимает i: int: 6 и отвечает 8. Нативная игла (full-suite:270) — маршрут нативного транслятора, недоступен (указание -39); расхождение — наблюдение.'),
(D+'composed_value_method_refused.lm2','feb7d084070f3f7c1cfa5799653e34f076fdf458066602dc867c90eab5b9dfef','selfbuild/inputs.list + full-suite.tsv:267 (refuses: ' + RCV + ')',D+'composed_value_method_refused.expected',F1,'B','(пример в drafts/) FArea','','11',
 'Перенос в drafts/. RUN (run-381): графовый маршрут отвечает 3. Нативная игла (full-suite:267: ' + RCV + ') — маршрут нативного транслятора, недоступен (указание -39); расхождение — наблюдение.'),
(D+'copy_name_codes.lm2','fcc316247e14122c6b704856cd90f865a4b1fe2330db0fbaeca9e689520599e8','selfbuild/inputs.list + full-suite.tsv:204 (runs, вход 7)',D+'copy_name_codes.expected',F0,'B','(набросок)_areas копий; Observed','','11',
 'Текст не готовился. Коды копий по именам (copy/merge-семейство) на машинном входе 7 (правило 22; квалификация — правило 27/35). Набросок после решения о входе.'),
(D+'data_field_top_and_nested_control.lm2','d970dab0dba13b09f60fe11b8fe31915f3653df1cf308891b680d32070b6dff1','selfbuild/inputs.list + full-suite.tsv:323 (runs, вход 7)',D+'data_field_top_and_nested_control.expected',F0,'B','(набросок)_areas полей; Observed','','11',
 'Текст не готовился. Поля данных верхнего уровня и вложенного управления на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'declaration_site.lm2','31f3838798d655ce605b99264ea6d31211ede34fd7c4918e7707a1b3b32dd25c','selfbuild/inputs.list + full-suite.tsv:243 (runs, вход 7, часть dyn/declaration_site_part.lm2)',D+'declaration_site.expected',F0,'B','(набросок) FirstArea; PartLastArea; Observed','','11',
 'Текст не готовился. Объявление читается на своём месте (дефект прежнего прохода «чужая текущая запись»); часть declaration_site_part.lm2 — парный файл. Машинный вход 7 (правило 22). Набросок: FirstArea/PartLastArea с @: p int @ x после решения о входе.'),
(D+'declaration_site_part.lm2','34ce6b6ff8f1b584b28c59d71ae07a66e24bea7cfedfe411baef15da8df7bc95','selfbuild/inputs.list (часть suite-строки 243)',D+'declaration_site_part.expected',F0,'B','(набросок) PartLastArea','','11',
 'Текст не готовился. Парная часть declaration_site.lm2: последний метод части объявляет указатель p. Машинный вход 7. Набросок после решения о входе и о парных частях.'),
(D+'declared_source_interface.lm2','ad23510bebbb9ffcff7c98c2f8d8b27013d8be8ae0c8c47d041bcc6aa76e5531','selfbuild/inputs.list + full-suite.tsv:283 (runs, вход 7)',D+'declared_source_interface.expected',F0,'B','(набросок)_areas интерфейса; Observed','','11',
 'Текст не готовился. Интерфейс объявленного источника на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'entry_admission_order.lm2','eefe079d906a7c2b90c97e500bb83421beea3ad7436d1f40f498136daec40abe','selfbuild/inputs.list + full-suite.tsv:189 (runs, вход 7)',D+'entry_admission_order.expected',F0,'B','(набросок)_areas входа; Observed','','11',
 'Текст не готовился. Порядок допуска на входе (29 форм) на машинном входе 7 (правило 22; порядок фактических — правило 45). Набросок после решения о входе.'),
(D+'exact_scalar_storage.lm2','4edd95ed8f859f75af2c8b86b19b5500e5e8b80f59408589c32b4bfd63d8d4e9','selfbuild/inputs.list + full-suite.tsv:284 (machine, вход 7, es_storage_check)',D+'exact_scalar_storage.expected',F0,'B','(набросок)_areas хранения; Observed','','11',
 'Текст не готовился. Точное хранение скаляров (machine-режим, es_storage_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'execution_gc_native.lm2','42c5614f15b8c42ddc37efce1a856d73c778c0ca281d1143bbd1835187862fc8','selfbuild/inputs.list + full-suite.tsv:287 (runs, вход 7)',D+'execution_gc_native.expected',F0,'B','(набросок)_areas GC; Observed','','11',
 'Текст не готовился. GC при выполнении в нативном маршруте на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'execution_gc_roots.lm2','108bd97e161081eec40fb7d1b77f47aa3745cd20dff7e45c7af774f959b1517b','selfbuild/inputs.list + full-suite.tsv:285 (machine, вход 7, eg_roots_check)',D+'execution_gc_roots.expected',F0,'B','(набросок)_areas корней GC; Observed','','11',
 'Текст не готовился. Корни GC (machine-режим, eg_roots_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'formal_default_form_refused.lm2','9e998aa50d9874c3d2f04b700fdc9fbf8a7cf7dbe1bf9d230e954a3ea09b0f13','selfbuild/inputs.list + full-suite.tsv:166 (refuses: d has no argument a: its written default is not a literal value and is not built)',D+'formal_default_form_refused.expected',F1,'B','(пример в drafts/) DArea','','11',
 'Перенос в drafts/. RUN (run-382): отказ НЕ воспроизведён — умолчание-выражение int: a (2 + 3) построено, вызов проходит, выход 0. История: прежний лимит снят (по образцу п.5, указание -39); нативная игла (full-suite:166) — маршрут нативного транслятора, недоступен.'),
(D+'formal_default_none_refused.lm2','9cbc82f5d22321662500bcaf71c8f7727faf5de1f8aa2a2f7def50a5eb1116f9','selfbuild/inputs.list + full-suite.tsv:165 (runs, вход 7)',D+'formal_default_none_refused.expected',F0,'B','(набросок) EArea; Observed','','11',
 'Текст не готовился. Отказ 293 отменён решением автора 2026-11-16: вызов без аргумента x выполняется, x без инициализации, тело читает y (текст уже в положительной форме, вызов e(y := 3)). Машинный вход 7 (правило 22). Набросок: EArea (int: x; int: y 7) после решения о входе.'),
(D+'formal_default_type_refused.lm2','6806e6ab0bec6c8e3c7b18656ecc1d249acfbd71c9e092f0d6e39e8ca10ffdc8','selfbuild/inputs.list + full-suite.tsv:167 (refuses: a formal\'s written default is no value of its type)',D+'formal_default_type_refused.expected',F1,'B','(пример в drafts/) C1Area','','11',
 'Перенос в drafts/. RUN (run-378) --exit 2: отказ воспроизведён в моём маршруте на сборке — build answered 2 (char: c 300 отвергнуто при построении). Нативная игла (full-suite:167) — маршрут нативного транслятора, недоступен (указание -39); расхождение стадии/кода — наблюдение.'),
(D+'formal_defaults.lm2','9f5f82c393a23cf451af94bb3a6b65d086821dc996338b9ffed39a140a960e85','selfbuild/inputs.list + full-suite.tsv:164 (runs, вход 7)',D+'formal_defaults.expected',F0,'B','(набросок)_areas умолчаний; Observed','','11',
 'Текст не готовился. Умолчания формалей (27 форм) на машинном входе 7 (правило 22; умолчания сохраняются правилом 3). Набросок после решения о входе.'),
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
    if len(p) > 8 and p[8] == '11':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '11')
print('batch 11 rows:', n, 'tally:', dict(c))
