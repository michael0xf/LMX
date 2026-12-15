# Расписка Haiku: черновики партии s1 (SONNET-HAIKU-TESTMIG-20261129-30)

Черновики: dev/test_migration/haiku/batches/s1/<путь как в базе>. Конвертер: s1/convert_s1.py, проверка: s1/accept_s1.py.
Строки списков не менялись. Файлы вне haiku не менялись. Коммитов нет.

## Состав: почему не 20

Исходники владельца sonnet со строкой runs (роль SOURCE): 21. Из них 3 машины cdoor (clock_machine, deadline_machine,
schedule_machine) — класс B по правилу 30 (Q-P5-2), в черновики не взяты. Остаётся 18. Из 18 четыре — класс B по правилам 32
и 38 или по S1 (callable и merge): rr2/unit_rr2_qualified_merge_callable, rr2/unit_rr2_qualified_merge_immutable,
os/os_callable_result, os/os_requirements. Черновики не делались. Итого 14 черновиков. Двадцать по этому критерию
не набирается; прошу решить, какие 6 добавить (например, SOURCE со строкой refuses с контролем, или исходники без runs).

## Черновики и результаты

Прогон: run_texts.py с кодом из строки реестра (full-suite.tsv, smoke.tsv или smoke-kernel225.tsv); значения из журнала
того же файла (build2/test_migration/run-NNN/000.log).

| черновик | ожидание | прогон | журнал | примечание |
| --- | --- | --- | --- | --- |
| bits/bit_values | 7 (full-suite:49) | FAIL, ответ 4 | run-306 | беззнаковые значения и битовые операторы не исполняются (наблюдение; native не проверен); код 4 не отделён от ошибки переделки |
| cdoor/c_call_one_actual | 7 | не прогоняется | — | после правила 12 локальные объявления `@char: s "abc"`, `@char: p 0`, `@char: q 0` — скалярные ссылки с значением |
| sha/sha256_vectors | 7 (full-suite:53) | FAIL, ответ 3 | run-307 | вызов sha256_bytes не объявлен в тексте (внешний модуль, открытый вопрос O-3); код 3 — неразрешённое внешнее имя |
| suite/entry_large | 1011 (full-suite:56) | PASS | run-308 | журнал: 42 проверки, ни одной с ошибкой; выход 1011 совпал с ожиданием |
| suite/entry_negative | -12 (full-suite:55) | PASS | run-309 | журнал: 42 проверки, ни одной с ошибкой; выход -12 совпал с ожиданием |
| cdoor/define_struct_tm | 7 (full-suite:32) | не прогоняется | — | define: |
| os/os_bodies | 7 (full-suite:13) | не прогоняется | — | блок os: |
| os/os_implements | 7 (full-suite:22) | не прогоняется | — | блок os: |
| os/os_select_only | 7 (full-suite:16) | не прогоняется | — | блок os: |
| os/os_signatures_differ | 7 (full-suite:18) | не прогоняется | — | блок os: |
| os/os_throws | 7 (full-suite:14) | не прогоняется | — | блок os: |
| os/os_unselected_invalid | 7 (full-suite:17) | не прогоняется | — | блок os: и define: |
| os/os_walk_values | 7 (smoke.tsv:7) | не прогоняется | — | блок os: |
| os/unit_os_prologue | 7 (full-suite:15) | не прогоняется | — | блок os: (Q-P5-3: класс A, по правилам 1 и 43) |

Для всех 14 черновиков: parse-check (check_texts.py) — 14 из 14 (build2/test_migration/check-54).

## Приёмка по существу (accept_s1.py)

- F: формалы первыми — 14 из 14 (первые объявленные места области равны формалам базового заголовка по порядку).
- D: объявление до использования — 14 из 14 (в дочернем блоке области локал не используется выше своего объявления).
- C: число вызовов каждого прежнего fn равно числу вызовов `area\name(` в черновике; неквалифицированных вызовов не осталось — 14 из 14.
- O: старых голов (fn:, sub:, sendMessage, receiveMessage) и старых объявлений `@: имя Тип` вне областей не осталось — 14 из 14.
- Проверка самой проверки: на испорченной копии bit_values (формалы переставлены, локал использован до объявления) обе ошибки найдены.
- Отказных черновиков нет (контроли не требуются).

## Что изменено конвертером по правилам

- Правило 1 и 3: fn: name (формалы) RET -> @: name_case ( формалы, return, тело дочерним блоком name, end: name, ) .
- Правило 12: формалы `@: p char` -> `@char: p`; локальные `@: s char "abc"` -> `@char: s "abc"`.
- Правило 41: результат `char@` -> `return: @char`; `@: char` -> `return: @char`.
- Правило 6: все вызовы преобразованных имён -> area\name( (в том числе рекурсивные).
- Правило 10: sendMessage -> send. Комментарии сохранены (правило 15).

## Хэши (SHA-256)

- 7b7c79970cb29fbf77502ea0a4d498e7f778a8c790725549c5921e9ae5516ec3  batches/s1/selfbuild/tests/bits/bit_values.lm2
- 3bb369a01ad0daf438cad75fbcd72518b4b95440a938c553287521eae772dcc4  batches/s1/selfbuild/tests/cdoor/c_call_one_actual.lm2
- b736b8b89b6d7251f211bf6bcb64c889a8dc89e3d2a1b91a07e957e7ed2ca6c1  batches/s1/selfbuild/tests/cdoor/define_struct_tm.lm2
- 9512e10687947e7ab94bb71a35d735d9b5c7d026aa7ee9c25902f78619101ce4  batches/s1/selfbuild/tests/os/os_bodies.lm2
- 0eddb8d0643e9afcb3db13f93da505aae70bc7d86f8efea197b6ad441886b113  batches/s1/selfbuild/tests/os/os_implements.lm2
- 66a9eff269365877a37ca1469d47666ff647f35dafd27d6e2a4c141e2825bdbc  batches/s1/selfbuild/tests/os/os_select_only.lm2
- fce2afc59b5a94540fa47234d367a1ace4e3eb54c5631f67169304db907ed401  batches/s1/selfbuild/tests/os/os_signatures_differ.lm2
- 0403cb6df56a1de162a36c5ae5f1259e733ba0f76725f6acba1e583524b53478  batches/s1/selfbuild/tests/os/os_throws.lm2
- bf06a514c57d9c922cf640c2036e6ffabf3f1564a17ecb56c72aaa1bf3b432a3  batches/s1/selfbuild/tests/os/os_unselected_invalid.lm2
- 2706d31104adbc18232bcbd549b7248aa969a3730b1dde4be3218e769d934d7f  batches/s1/selfbuild/tests/os/os_walk_values.lm2
- 48c019f353d953f48d5288227e948a18a21d864bae9c086c7b2db1a89c7eb82c  batches/s1/selfbuild/tests/os/unit_os_prologue.lm2
- 98a3369cea6052ef53f7b00c5a0af39dec96b29fceeda89cdab9802ad85d77fc  batches/s1/selfbuild/tests/sha/sha256_vectors.lm2
- 318c19b1f6919fa7c8b63a557976d9ffdd8524f4013a46c4dc1a6a4db1d92cbc  batches/s1/selfbuild/tests/suite/entry_large.lm2
- 9c0bcf4f5e69dacac05fc53bb6ab487e3fd09c2dfc152d732f884b9774109e1e  batches/s1/selfbuild/tests/suite/entry_negative.lm2
- fd5ae3b422c29d887db66bee50b1b9550f8c4805e01423ffd56bda9b3f9980be  s1/convert_s1.py
- 876b152423c2bc311e868369da05879f47efc446ad29cfa29884268d518a4dc3  s1/accept_s1.py

## Что не сходится с приёмкой

1. Число черновиков: 14 из 20 (см. «Состав»).
2. Два прогона FAIL (bit_values, sha256_vectors) — причины записаны, но не доказаны: код 4 и код 3 не отделены от ошибок переделки.
3. c_call_one_actual: в базе локалы записаны старой формой `@: s char "abc"` (selfbuild/tests/cdoor/c_call_one_actual.lm2:9); правило 12 переводит их в скалярные ссылки `@char: s "abc"`, которые интерпретатор не исполняет. Поэтому прогон не выполнен; «скалярность» — следствие правила 12, не свойство исходника.
