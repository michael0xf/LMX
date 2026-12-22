# Прогоны случаев переводчика по одному: отчёт

Дата: 22 декабря 2026. Срез: `main` (ac4e72703), только `lmx-dev/kernel-3`, `seed`, `tools/lmx_dev`, в WSL `/tmp`. Каждый случай переведён инструментом ядра (`tool_check_wsl.sh`, `translate`) отдельно, при свободной блокировке (проверено скриптом перед каждым запуском); доступно в WSL при старте: 5779–6785 МиБ. Приёмка не менялась, строки в `tools/lmx_dev/acceptance_cases.tsv` не добавлены.

## Итоги

| класс | число | случаи |
|---|---|---|
| принято (код 0): долг обхода для Sonnet | 7 | refused_const_write, refused_static_incompatible, refused_pointer_variable, refused_const_frame, refused_conversion_route, refused_missing_input, refused_uninit_consumption |
| «not written yet» (код 15): форма программы не записана, не доказательство | 7 | refused_required_call, refused_immutable_write, refused_depth_method, refused_candidate_required, refused_declared_failure, refused_pointer_leaf_write, refused_split_head_b |
| другой отказ, читатель (код 9): не то правило, что в предложении | 2 | refused_eq, refused_sys_translate_error |
| код 11, но причина другая или сообщений два: решает Опус | 5 | refused_nul_key, refused_excess_argument, refused_shape_mismatch, refused_wrong_arity, refused_split_head |

Отказ, совпадающий с предложением и без постороннего сообщения, не получен ни в одном случае. Код 11 даёт пять случаев. Только `refused_wrong_arity` несёт в первом сообщении причину из предложения (арность); его второе сообщение — о незаписанном `cast`. `refused_split_head` первым сообщением говорит о числе значений («one value»), это близко к предложению, но не «two values»; тоже второе сообщение о `cast`. Решение по обоим оставлено Опусу. Пересмотр 22 декабря: по указанию Опуса эти два случая доказывают своё предложение (раздел «Пересмотр» ниже).

## Таблица по случаям

| случай | код | первое сообщение (дословно) | c_sha256 (принято) | класс и примечание |
|---|---|---|---|---|
| refused_eq | 9 | test/refused_eq.lm2:7: an expression that the rules of the operations refuse | — | другой отказ: другой отказ: код 9 (правило выражения, строка 7 — `==`), не код 11 |
| refused_required_call | 15 | a form is not written yet: call_method required, in RefusedRequired\G\g | — | не записано (15): не записано (15): форма программы (вызов метода с required), не доказательство |
| refused_const_write | 0 | - | c58ac4a41166ee49ddc22da55dfafc095407dd89dded52460b1d01de6f8a3f9f | принято: принято: кода 0, переводчик выдал C (долг обхода) |
| refused_immutable_write | 15 | a form is not written yet: call_method immutable, in RefusedImmutable\run | — | не записано (15): не записано (15): форма программы (immutable), не доказательство |
| refused_static_incompatible | 0 | - | fe38ebd2c18675a0c84089356fbc9e7c4acbe169a0d96f2d884d0e5eec9f0f22 | принято: принято: кода 0, переводчик выдал C (долг обхода) |
| refused_pointer_variable | 0 | - | 995563f5706efd9be37f6594ad7ee0c8fe87248f7f0eae72fedf00eb7e856c66 | принято: принято: кода 0, переводчик выдал C (долг обхода) |
| refused_const_frame | 0 | - | 336a1577e74e03e237715b67b66af78ba2a3223d6c220a067152d71e44bb8b53 | принято: принято: кода 0, переводчик выдал C (долг обхода) |
| refused_sys_translate_error | 9 | test/refused_sys_translate_error.lm2:6: unmatched closing parenthesis | — | другой отказ: другой отказ: код 9 читателя на `a)`; программа не вызывает sys.translate, предложение не проверено (случай слабый) |
| refused_conversion_route | 0 | - | c23c759d0dc9f51ef268cf833310660c977bdb7b9d9060194b2eba6ccd59d770 | принято: принято: кода 0, переводчик выдал C (долг обхода) Снят как дубликат refused_static_incompatible (решение fable_pc, 22 декабря). |
| refused_nul_key | 11 | the sys operations are not written in this slice (section 7l); at the name \ | — | код 11, другая причина или два сообщения: код 11, но причина другая: форма sys.* программы не записана (7l); не доказательство |
| refused_depth_method | 15 | a form is not written yet: operand_field 1, in RefusedDepth\run | — | не записано (15): не записано (15): форма 1 + .(2) f(...) (operand_field), не доказательство |
| refused_candidate_required | 15 | a form is not written yet: call_method required, in RefusedCandidate\Cand | — | не записано (15): не записано (15): вызов с required (call_method), не доказательство |
| refused_excess_argument | 11 | the name is not declared x; the unit ... refused by L1Unit: a cast TYPE ... is not written in this slice | — | код 11, другая причина или два сообщения: код 11, но причина другая: имя x не объявлено (в программе присваивание x := 1, не объявление) и форма cast не записана; случай не проверяет предложение |
| refused_shape_mismatch | 11 | a head that is no word (a group or a language Array) has no C header form (L1_spec section 20), at the name x | — | код 11, другая причина или два сообщения: код 11, но причина другая: вход [5]int не имеет C-формы заголовка (L1_spec 20); не доказательство |
| refused_declared_failure | 15 | a form is not written yet: name int, in RefusedFailure\Unselected\fail | — | не записано (15): не записано (15): name int внутри fail-метода (throws), не доказательство |
| refused_missing_input | 0 | - | 0b0563fd029c2c45916487c8851e94afbca71ceb67d8913d29ce7bc8c566b184 | принято: принято: кода 0, переводчик выдал C (долг обхода) |
| refused_pointer_leaf_write | 15 | a form is not written yet: call_method var@, in RefusedLeafWrite\run | — | не записано (15): не записано (15): форма var@ (запись в лист-указатель), не доказательство |
| refused_wrong_arity | 11 | the call gives more actuals than the method has inputs 3; plus: a cast TYPE that is not one system TYPE name is not written in this slice (at the name cast) | — | код 11, другая причина или два сообщения: код 11: первое сообщение — арность (как в предложении), второе — незаписанная форма cast в L1; сомнительно, решает Опус |
| refused_uninit_consumption | 0 | - | 0bca4d39c450fcd4d21e260c6b3f8d5ea803907e2f3392742b8803a8e8ac1b07 | принято: принято: кода 0 (долг обхода); программа объявляет u :int, а не uninit:T — случай не проверяет предложение |
| refused_split_head | 11 | a single declaration has one value 0; plus: a cast TYPE that is not one system TYPE name is not written in this slice (at the name cast) | — | код 11, другая причина или два сообщения: код 11; первое сообщение «one value», не «two values» как ждёт предложение; второе — незаписанный cast; сомнительно, решает Опус |
| refused_split_head_b | 15 | a form is not written yet: array_of_structure x, in RefusedSplitHeadB\run | — | не записано (15): не записано (15): array_of_structure (форма [2] @(1)int), не доказательство |

## Замечания к моим программам

- `refused_eq` (код 9, читатель на строке 7): предложение говорит, что переводчик отказывает `==`; здесь отказ раньше, на чтении. Программа ничего другого не проверяет.
- `refused_sys_translate_error`: программа содержит только лишнюю `)`, `sys.translate` не вызывается. Предложение о `sys.translate` ею не проверено. Нужна программа, которая вызывает `sys.translate` на ошибочном входе.
- `refused_nul_key`: программа вызывает `sys.priority`, операции `sys.*` в срезе не записаны (раздел 7l). Код 11 здесь получен по этой причине.
- `refused_excess_argument`: в программе присваивание `x := 1`, а предложение говорит об объявлении (`one declaration`). Имя `x` не объявлено. Случай не проверяет предложение.
- `refused_uninit_consumption` (принято): программа объявляет `u :int`, предложение говорит о `uninit:T`. Принятие здесь не значит, что `uninit:T` проверено.
- `refused_shape_mismatch`: вход `x :[5]int` не имеет C-формы заголовка в L1 (L1_spec, раздел 20), отказ по этой причине, не по размеру.
- `refused_split_head`: первое сообщение «a single declaration has one value 0», а не «declaration with two values», которого ждёт предложение (Опус). Решение за Опусом.

В трёх случаях (`refused_excess_argument`, `refused_wrong_arity`, `refused_split_head`) стоит одна и та же строка: «a cast TYPE that is not one system TYPE name is not written in this slice». Она появляется как второе сообщение там, где первое — другой отказ, и не отделяет причину.

## Что не сделано

- Ни один случай не добавлен в приёмку.
- Случаи «не записано (15)» и «другой отказ» не будут переведены заново, пока не записаны формы, которых они требуют.
- Пять программ не проверяют своё предложение: `refused_eq`, `refused_sys_translate_error`, `refused_nul_key` (операции `sys.*` не записаны, пока не проверить), `refused_excess_argument`, `refused_uninit_consumption` (принято, но `uninit:T` не записано в программе). Переписать их можно только по твоему GO: по правилу случай должен проверять предложение, а не обходить его.

## Пересмотр по указаниям Опуса (22 декабря 2026)

Прогоны не повторялись. Классы пересмотрены по `html/LMX_semantics.en.md:1428–1439` и `:2284`: нативный L2 не делает автоматических проверок (:1435); тип операндов, чтение места без значения, доступ и запись в константу по имени проверяет скомпилированный L3 (:1438); проверку вызова и его данных при компиляции делает режим «Compilation» (:1428), он относится ко всем уровням, в том числе к L2 (:1171).

| случай | результат прогона | уровень | что дальше |
|---|---|---|---|
| refused_const_write | принято (0) | L3 (:1438) | не долг Sonnet; программа остаётся |
| refused_const_frame | принято (0) | L3 (:2284, :1438) | не долг Sonnet; программа остаётся |
| refused_uninit_consumption | принято (0) | L3 (:1438) | не долг Sonnet; программа остаётся (`u :int`, а не `uninit:T`) |
| refused_missing_input | принято (0) | L2 (:2483 о some/ok/err/done) | программа должна стать `some()` или одной из четырёх форм (15.1.2); ждёт их записи; сейчас не переписана |
| refused_static_incompatible (refused_conversion_route снят) | принято (0); одна программа `take\go("text")` | L2: решение fable_pc (:229, :1712) | остаётся с refused:11 и долгом Sonnet; refused_conversion_route удалён как дубликат |
| refused_pointer_variable | переписана по :2051–2057 (`point :Point`, `T :lmx type(point)`, `p :@T @ColoredPoint`) | L2 (:1428) | не прогонялась; ждёт цикла; форма `point :Point` в тестах не встречалась |
| refused_eq | переписана в заголовке: ожидание refused:9 | L2 (:517: читатель отказывает кодом 9) | не прогонялась; ждёт цикла |
| refused_excess_argument | переписана по :1182–1188 (`take\go(x :int producer())`, у `go` нет входов) | L2 (:1428, прямой вызов) | не прогонялась; ждёт цикла |
| refused_wrong_arity | доказывает предложение (по Опусу) | L2 (:1428, прямой вызов) | строка приёмки предложена в `patches/acceptance-rows-refused-20261222.tsv` |
| refused_split_head | доказывает предложение (по Опусу) | L2 (:913 грамматики) | строка приёмки предложена там же |
| refused_nul_key | не записано: `sys.*` | L3 (:1437) | без изменений, ждёт sys.* |
| refused_sys_translate_error | программа не проверяет предложение | L2 (:3776) | без изменений, ждёт программы с sys.translate |

## Перепрогон трёх переписанных случаев (22 декабря, после цикла координатора)

HEAD при прогоне — `0b4387cf2`. Инструмент собран из `seed/linux/lmx.c` этого HEAD, его хэш `9ba73a1e…`. Прогоны 21 случая шли на инструменте `3b8ae1d5…` (HEAD `ac4e72703`), поэтому перепрогон трёх случаев сравнивается только сам с собой. Остальные 21 случай на новом инструменте не перепрогонялись.

| случай | ожидание | результат | класс |
|---|---|---|---|
| refused_eq | refused:9 (читатель, :517) | код 9, строка 7: «an expression that the rules of the operations refuse» | **проходит** по ожиданию refused:9 |
| refused_excess_argument | refused:11 (:1188) | код 15: «a form is not written yet: declaration go» | не записано: объявление как фактический аргумент вызова (:1182–1186); правило :1188 не проверено |
| refused_pointer_variable | refused:11 (:2057) | код 15: «a form is not written yet: call_method type» | не записано: `type(point)`; правило :2057 не проверено |

Новые формы, найденные перепрогоном (в `TRANSLATOR-FORMS-NOT-WRITTEN-20261222.md` их нет): объявление как фактический аргумент вызова и операция `type(...)`. Форма `point :Point` не дошла до проверки: раньше на ней стоит `type(point)`.

Строка приёмки для `refused_eq` предложена в `patches/acceptance-rows-refused-20261222.tsv`. Строки для двух остальных — только после прохождения.
