# Расписка Haiku: партия -35 (SONNET-HAIKU-TESTMIG-20261129-35): sub_call_os по правилу 16, таблица причин B

Итог по 58 исходникам владельца sonnet: черновик C - 25, класс B с причиной - 33.
Изменения относительно расписки -31: method_above_os и method_above_unit C -> B (ранний вызов); sub_call_unit B -> C (правило 16). Строки списков не менялись.
Файлы вне haiku не менялись, коммитов нет.

## Правила 44-45 (e7172b03b)

Классы строк не изменились. Корневое объявление с вызовом есть в calls_unit_below_unit (строка 14, вызов os_run),
root_path_read_unit (строка 7, PASS) и callable_value_unit (строка 15, класс B по callable). Вызов переписан по правилу 6
как area\name(...) в тех же местах, что и в проходящем root_path_read_unit. calls_unit_below_unit остаётся B по
правилу 25 (node из перенесённого тела пишет корневое поле hits). named_call_below_unit и calls_unit_below_unit вызывают
функции, объявленные ниже; база named_call_below_unit даёт exit 3 без переноса, порядок выбора по правилу 45 этот
результат не меняет: класс B с причиной базы.

## Приёмка (accept_s2.py, 32 черновика)

- F формалы первыми: 32 из 32. D объявление до использования: 32 из 32. C число вызовов прежних fn: 32 из 32.
- O старые формы: 32 из 32 (fn:, sub:, sendMessage, receiveMessage, @: имя Тип вне областей не остались).
- Разбор check_texts: 36 из 36 до удаления четырёх callable-черновиков (lib_m, lib_owner, callable_value_os/unit).
- node в черновиках: количество совпадает с базой; пересчёт по правилу 21 отмечен в классе каждой строки.
- private: в 58 базовых текстах 0 вхождений (поиск по самим файлам).

## Раннее использование области выше её объявления (поиск -33 по всем текстам s2)

- Поиск по строке имени области и по неквалифицированному вызову имени выше его объявления: 10 текстов.
  method_above_os, method_above_unit (os_twice); calls_unit_below_os, calls_unit_below_unit (helper);
  named_call_below_os, named_call_below_unit, root_colon_above_os, root_colon_above_unit,
  root_vertical_above_os, root_vertical_above_unit (os_bump). Класс B по правилам 37 и 39, порядок не меняется.

## Правило 16 (sub_call_unit)

- Состояние вынесено в именованную запись @: Observed (int: hits 0) в DATA; запись и чтение явным путём Observed\hits.
- Ожидание по правилам 46 и 16: два вызова os_tick пишут Observed\hits как элемент массива, count() = 2, выход 2 + 5 = 7.
- Прогон: run_texts --exit 7, журнал build2/test_migration/run-360: 42 проверки, без ошибок (PASS).
- База sub_call_unit даёт PASS (exit 7): журнал run-351.
- Правило 16 применено только к sub_call_unit. Три других регрессии по node (calls_unit_below_unit, root_colon_above_unit,
  root_vertical_above_unit) содержат вызов выше объявления; класс B остаётся по правилам 37 и 39 независимо от node.

## Прогоны unit-близнецов с exit 7 (журналы run-337..346, run-360)

- PASS: forward_header_unit (338), hidden_input_unit (339), recursion_unit (342), root_path_read_unit (344),
  sub_call_unit (run-360, после правила 16).
- method_above_unit (340): PASS, но класс B по правилам 37 и 39 (ранний вызов os_twice); прогон не засчитан.
- FAIL exit 3: calls_unit_below_unit (337), named_call_below_unit (341), root_colon_above_unit (343),
  root_vertical_above_unit (345). База: calls_unit_below_unit, root_colon_above_unit, root_vertical_above_unit PASS;
  named_call_below_unit exit 3 и в базе.
- Os-близнецы и refuses не прогонялись: os: не исполняется интерпретатором; отказы translate здесь недоступны.
- os_item_refused: причину проверить нечем, translate недоступен; позиция 4:9 сохранена, класс C с этой пометкой.

## Правило 46 (три общих правила плана v3)

- Ожидания выведены из правила: DATA вызова — parent цели; namespace вводит имена по объявлениям; физический слот
  пишут как элемент массива без проверки смысла. Сверка с прогонами выше. Конкретное противоречие с этими правилами:
  на физическом слоте есть проверка формы модификатора (lmx_graph.lm2:2497-2498 и 1942-1943: операндов != 1, код 2);
  она уже записана в каталоге const-write-guards как класс К. Остальное в расписке противоречий не выявило.

## Итог по 58 исходникам

| исходник | класс | причина или примечание |
| --- | --- | --- |
| bits/bit_values | C | черновик s1; прогон FAIL 4 (run-306), битовые операторы не исполняются |
| cdoor/c_call_one_actual | C | черновик s1; не прогоняется: скалярные ссылки после правила 12 |
| cdoor/define_struct_tm | C | черновик s1; не прогоняется: define: |
| cdoor/clock_machine | B | машина cdoor, класс B по правилу 30 (Q-P5-2) |
| cdoor/deadline_machine | B | машина cdoor, класс B по правилу 30 (Q-P5-2) |
| cdoor/schedule_machine | B | машина cdoor, класс B по правилу 30 (Q-P5-2) |
| os/os_bodies | C | черновик s1; не прогоняется: os: |
| os/os_callable_result | B | callable формал/результат, правила 32 и 38 (Q17) |
| os/os_implements | C | черновик s1; не прогоняется: os: |
| os/os_requirements | B | callable формал, правила 32 и 38 (Q17) |
| os/os_select_only | C | черновик s1; не прогоняется: os: |
| os/os_signatures_differ | C | черновик s1; не прогоняется: os: |
| os/os_throws | C | черновик s1; не прогоняется: os: |
| os/os_unselected_invalid | C | черновик s1; не прогоняется: os: и define: |
| os/os_walk_values | C | черновик s1; не прогоняется: os: |
| os/unit_os_prologue | C | черновик s1; не прогоняется: os: (класс A, Q-P5-3) |
| rr2/unit_rr2_qualified_merge_callable | B | callable, правила 32, 38 (Q17, Q22) |
| rr2/unit_rr2_qualified_merge_immutable | B | класс B по S1 (слияние с immutable) |
| sha/sha256_vectors | C | черновик s1; прогон FAIL 3 (run-307): внешний sha256_bytes, O-3 |
| suite/entry_large | C | черновик s1; прогон PASS, выход 1011 (run-308) |
| suite/entry_negative | C | черновик s1; прогон PASS, выход -12 (run-309) |
| os/os_item_refused | C | черновик s2; позиция 4:9 совпала; отказ на фазе translate здесь не проверен |
| os/os_implements_refused | B | позиция: реестр 21:23 (tests/l2/suite: 21:30); вызов переписан, строка не найдена |
| os/os_unknown_name_refused | B | позиция 6:21 -> 8:25 (сдвиг переноса); строка реестра не совпадает |
| os/os_duplicate_refused | B | позиция 8:9 (заголовок fn) переписана в область; строки нет в черновике |
| os/os_branch_head_refused | B | позиция 7:5 -> 10:5 (сдвиг переноса) |
| os/os_branch_twice_refused | B | позиция 7:5; строка win: встречается дважды, точная позиция не определена |
| os/os_second_block_refused | B | позиция 12:1; строка os: встречается дважды, точная позиция не определена |
| bits/bit_reference_refused | B | позиция 3:5 -> 6:9 (сдвиг переноса); не прогоняется: битовые операторы |
| bits/bit_mixed_refused | B | позиция 5:9 -> 7:13 (сдвиг переноса); не прогоняется: битовые операторы |
| lib/lib_owner | B | callable формал (nullary), правила 32 и 38; связка LIBS не прогоняется run_texts |
| lib/lib_a | B | node в библиотеке, правило 21: путь не определён; связка не прогоняется |
| lib/lib_b | B | node в библиотеке, правило 21: путь не определён; связка не прогоняется |
| lib/lib_c | B | node в библиотеке, правило 21: путь не определён; связка не прогоняется |
| lib/lib_m | B | callable формал (unary), правила 32 и 38 |
| native_closure_values | B | predef: машинный модуль (правило 30), callable; строки ожидания нет |
| os_twins/callable_value_os | B | callable формал, правила 32 и 38 (Q17, Q18) |
| os_twins/calls_unit_below_os | B | node (правило 21), не прогоняется: os: |
| os_twins/forward_header_os | C | черновик s2; не прогоняется: os: |
| os_twins/hidden_input_os | C | черновик s2; не прогоняется: os: |
| os_twins/method_above_os | B | ранний вызов os_twice_case выше объявления (правила 37, 39), порядок не меняется |
| os_twins/named_call_below_os | B | node (правило 21), не прогоняется: os: |
| os_twins/recursion_os | C | черновик s2; не прогоняется: os: |
| os_twins/root_colon_above_os | B | node (правило 21), не прогоняется: os: |
| os_twins/root_path_read_os | C | черновик s2; не прогоняется: os: |
| os_twins/root_vertical_above_os | B | node (правило 21), не прогоняется: os: |
| os_twins/sub_call_os | C | правило 16: Observed\hits; не прогоняется: os:; ожидание win 7, default 9 (правило 46) |
| os_twins/callable_value_unit | B | callable формал и вызов placed(os_note 3), правила 32 и 38 |
| os_twins/calls_unit_below_unit | B | регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25) |
| os_twins/forward_header_unit | C | черновик s2; прогон PASS (exit 7) |
| os_twins/hidden_input_unit | C | черновик s2; прогон PASS (exit 7) |
| os_twins/method_above_unit | B | ранний вызов os_twice_case выше объявления (правила 37, 39); прогон был PASS, до приёмки -33 |
| os_twins/named_call_below_unit | B | база даёт exit 3 без переноса; не проходит ни в базе, ни в черновике |
| os_twins/recursion_unit | C | черновик s2; прогон PASS (exit 7) |
| os_twins/root_colon_above_unit | B | регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25) |
| os_twins/root_path_read_unit | C | черновик s2; прогон PASS (exit 7); корневое объявление с вызовом, правило 44 |
| os_twins/root_vertical_above_unit | B | регрессия: exit 3 (база PASS); node из перенесённого тела (правило 25) |
| os_twins/sub_call_unit | C | правило 16: Observed\hits (named record); прогон PASS exit 7 (база PASS 7) |

## Таблица: строка, класс B, причины по маршрутам (номер правила)

| строка | класс | маршрут (первый) | правило | прочие маршруты |
| --- | --- | --- | --- | --- |
| cdoor/clock_machine | B | машина (predef) | 30 | — |
| cdoor/deadline_machine | B | машина (predef) | 30 | — |
| cdoor/schedule_machine | B | машина (predef) | 30 | — |
| os/os_callable_result | B | callable | 32, 38; Q17 | — |
| os/os_requirements | B | callable | 32, 38; Q17 | — |
| rr2/unit_rr2_qualified_merge_callable | B | callable | 32, 38; Q17, Q22 | — |
| rr2/unit_rr2_qualified_merge_immutable | B | S1 (ожидание карточки) | без номера | — |
| os/os_implements_refused | B | позиция отказа | C; Q-P5-5 | — |
| os/os_unknown_name_refused | B | позиция отказа | C | — |
| os/os_duplicate_refused | B | позиция отказа | C | — |
| os/os_branch_head_refused | B | позиция отказа | C | — |
| os/os_branch_twice_refused | B | позиция отказа | C | — |
| os/os_second_block_refused | B | позиция отказа | C | — |
| bits/bit_reference_refused | B | позиция отказа | C | — |
| bits/bit_mixed_refused | B | позиция отказа | C | — |
| lib/lib_owner | B | callable | 32, 38 | — |
| lib/lib_a | B | node | 21 | — |
| lib/lib_b | B | node | 21 | — |
| lib/lib_c | B | node | 21 | — |
| lib/lib_m | B | callable | 32, 38 | — |
| native_closure_values | B | машина (predef) | 30 | — |
| os_twins/callable_value_os | B | callable | 32, 38; Q17, Q18 | — |
| os_twins/calls_unit_below_os | B | ранний вызов | 37, 39 | node (21) |
| os_twins/method_above_os | B | ранний вызов | 37, 39 | — |
| os_twins/named_call_below_os | B | ранний вызов | 37, 39 | node (21) |
| os_twins/root_colon_above_os | B | ранний вызов | 37, 39 | node (21) |
| os_twins/root_vertical_above_os | B | ранний вызов | 37, 39 | node (21) |
| os_twins/callable_value_unit | B | callable | 32, 38; Q18 | — |
| os_twins/calls_unit_below_unit | B | ранний вызов | 37, 39 | node (21, 25) |
| os_twins/method_above_unit | B | ранний вызов | 37, 39 | — |
| os_twins/named_call_below_unit | B | ранний вызов | 37, 39 | база без переноса (без номера) |
| os_twins/root_colon_above_unit | B | ранний вызов | 37, 39 | node (21, 25) |
| os_twins/root_vertical_above_unit | B | ранний вызов | 37, 39 | node (21, 25) |

## Сводка: сколько строк класса B открывает каждый маршрут

| маршрут | строк B (любой причиной) | номер правила |
| --- | --- | --- |
| node | 10 | 21, 25 |
| ранний вызов | 10 | 37, 39 |
| позиция отказа | 8 | C |
| callable | 7 | 32, 38 |
| машина | 4 | 30 |
| S1 | 1 | без номера |
| база без переноса | 1 | без номера |

Всего строк класса B: 33; класса C: 25.

## Хэши (SHA-256)

- 526b6efd6d89a20894794201e82bc0f1061682e800939f0a281643271232a82e  batches/s2/selfbuild/tests/bits/bit_mixed_refused.lm2
- 73789093e22884e7522df43eb5401befa55bf8323b85068346d0f3e8f5e03838  batches/s2/selfbuild/tests/bits/bit_reference_refused.lm2
- 8c0be0b6261de96905f2690330c1de0118333c414d630d236162e7608ade433f  batches/s2/selfbuild/tests/lib/lib_a.lm2
- a7d94829593872b00cac04de061352c173f5b3f1c9a82701d70a36c98d55fa65  batches/s2/selfbuild/tests/lib/lib_b.lm2
- 2b50f8bd5d47de2ffbb20ec50eb92c47f4c5b07defc9432fc1c0e48ce4ddeb99  batches/s2/selfbuild/tests/lib/lib_c.lm2
- 9402810699e80914325ba026eac2478e80293e7bca72cd8674e1c46ef5891b12  batches/s2/selfbuild/tests/os/os_branch_head_refused.lm2
- afd6cba3e4a12761195dfc392c868f1dd86561ea7e32167c31b13fbcf68352a7  batches/s2/selfbuild/tests/os/os_branch_twice_refused.lm2
- 82bc184c8a534da635ae850f2b18f04eea007349c8693701039778a44c585250  batches/s2/selfbuild/tests/os/os_duplicate_refused.lm2
- ae35641c7e17aea2566d127da8ae32efb2817a865823c6b2038e29aa29f3681f  batches/s2/selfbuild/tests/os/os_implements_refused.lm2
- 3149d2fad5f7684dbacb3a859cec87aa2fb03105327b5457f46d102e365111b7  batches/s2/selfbuild/tests/os/os_item_refused.lm2
- 7baf09d20a449003e1cf2310835b2003cf34e5f1fcb06a2276f21d82cb625c65  batches/s2/selfbuild/tests/os/os_second_block_refused.lm2
- afd5ccd217583c7380af553194d19f86cd9c9845d0409d8e48a16f28c9647720  batches/s2/selfbuild/tests/os/os_unknown_name_refused.lm2
- 9a63550da4508637e5112ae1bc231c098229764739732e6ec4f55f05927a3703  batches/s2/selfbuild/tests/os_twins/calls_unit_below_os.lm2
- 71dca474e35b332175be8d73bf8e4418f6fd4426f42ab8c73c5696d3930c3774  batches/s2/selfbuild/tests/os_twins/calls_unit_below_unit.lm2
- a5cd74155af647823e3f6ea2f2e3f7b7774b6b136caf7bbed7a6a84a32caa0f4  batches/s2/selfbuild/tests/os_twins/forward_header_os.lm2
- d99c37560555768a2440b225743413029ea093c0dda5f1939793c614dfaef47f  batches/s2/selfbuild/tests/os_twins/forward_header_unit.lm2
- ae4bca17fe019e4c2ae459876d88954eb5fb02e2e8b04db2e72e03faea9a6ea8  batches/s2/selfbuild/tests/os_twins/hidden_input_os.lm2
- 9136a24ccdc514779de008a795fcf9f6a7391f9c4591359ee7080f41b90dd1d4  batches/s2/selfbuild/tests/os_twins/hidden_input_unit.lm2
- a8cf1505fab13baa04f89aff3bf9b8f25f2fec8b026cf1839a1cbd337fa2658f  batches/s2/selfbuild/tests/os_twins/method_above_os.lm2
- 5c33c64c912740b91b2794f6d1d177f7ca664f109443f627d2e918e11eedb33f  batches/s2/selfbuild/tests/os_twins/method_above_unit.lm2
- c783cb14d14a27734b116405ad211656acb680197c17f3e5395e6db4649d3935  batches/s2/selfbuild/tests/os_twins/named_call_below_os.lm2
- 3b93036624449c9ef4f6fea5d0536fffd65f5394f7657d4ab2599bebb53312bd  batches/s2/selfbuild/tests/os_twins/named_call_below_unit.lm2
- e69a4cca7da2e46384a86615da5e8fff852c2a8c6bbf93a69629aa4cfcb4ce3b  batches/s2/selfbuild/tests/os_twins/recursion_os.lm2
- 12622d6b6c56c719e605de30b2a0bf66f297496dd8acd4e4c6da1761cccc2a52  batches/s2/selfbuild/tests/os_twins/recursion_unit.lm2
- 4db38dd0facbedee425b1eef56520ab65219a3cc0c9f786063b65f9adb4fe707  batches/s2/selfbuild/tests/os_twins/root_colon_above_os.lm2
- fc0a039c48c19708ae00a304cdb00564ec1a0706cf6a375b656478819a2d7784  batches/s2/selfbuild/tests/os_twins/root_colon_above_unit.lm2
- a25e7e118605e91909fe702b6bbef5483079b1880bc4ab561aa95f9ce303ff6d  batches/s2/selfbuild/tests/os_twins/root_path_read_os.lm2
- fd12e41ff79066099b1cfc10263aaf49c50fcffc02257f55b7a7ff67b510c474  batches/s2/selfbuild/tests/os_twins/root_path_read_unit.lm2
- c0ea8828369d5520e41c0d603b96882ba335466fed28fb2871243210836369ec  batches/s2/selfbuild/tests/os_twins/root_vertical_above_os.lm2
- 64af218104e672c2c2027a6fbc4df9a922671714c6e6523945ca0b5594d5a8dd  batches/s2/selfbuild/tests/os_twins/root_vertical_above_unit.lm2
- 9359fd124c92ccfee06059d5ff485337858467f0ca52a2c548e71d8a1098fa38  batches/s2/selfbuild/tests/os_twins/sub_call_os.lm2
- b046934d72f67937b7676779953df62448e969a3d560fb056a9a6cddb9a9dbc2  batches/s2/selfbuild/tests/os_twins/sub_call_unit.lm2
- bf56e7b8f534e2bb76971356d2f56f60dc524a8d5591223fb1337ef6514900f1  s2/convert_s2.py
- 89ea1c73abcbf4c9656f341784b6dfc3d76a8e0517fd439df5a1ca12c7125b25  s2/accept_s2.py
- cab9dccecde2177ea72648be8faa5bd58659dd2fc5bef60f155168bbee1bca52  s2/make_receipt35.py
