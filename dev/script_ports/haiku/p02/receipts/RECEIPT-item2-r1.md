# Расписка: пункт 2, docs/com.mtk.map/validation/static_check.py (уровень L2, промежуточный)

Пункт 2 таблицы `dev/HAIKU_SCRIPT_MIGRATION.md`. Эталон: `9c2d8d472` (по поручению Sonnet). Пункт 1 закрыт Sonnet (`ad97d592c`, `9c2d8d472`); пункт 3 не брался.

## Эталон и копия

- Копия эталона: `git archive 9c2d8d472` для `docs/com.mtk.map` и 14 файлов, на которые ведут локальные ссылки вне docs: `dev/application_sandboxes/check_coverage/README.md`, `docs/spec/LMX_grammar.ru.md`, `docs/spec/LMX_semantics.en.md`, шесть файлов `docs/spec/patterns/…`, `next_core_tasks_v3.md`, `selfbuild/src/l2src/p0_parser.lm2`, `tests/parser/current/expectations.json`. Каталогов по ссылкам нет. Полное дерево (1,09 ГБ) не копировалось.
- Эталонный запуск: `python -X utf8 -B docs/com.mtk.map/validation/static_check.py` в корне копии. Результат: код 0, stdout 173 байта, 26 файлов LMX, 516 определений, 104 ссылки, 67 файлов Java.
- Новый запуск: `docs/com.mtk.map/validation/static_check.exe` в той же копии.

## Хеши (SHA-256)

- app/static_check.exe: 66a79002bd65161e24c098576327e2e8a826f488594878b7c054d1d257bbb50b
- app/static_check.lm2 (= sc_core.lm2 + sc_tail.lm2 + os_block_static.lm2): c62dac049d0ea9c0e3b4ee242282df8dc09ed58684f99cb7521627621641e2fc
- app/sc_core.lm2: 7bb381c8a6942d32b3b217272e63b51951adb2b9babccea19a99e8faf78cd951
- app/sc_tail.lm2: da52f6599a81551cd4abde4310b84d2cfbf8565b08543eebdb2efc958b52e333
- app/os_block_static.lm2: 01ef112073181ea758c4e581270f3fc6c9c0fdd75c7e226bc9870a210a67b6d1
- app/port_build.py: 963039950e3ed0feabed788ca1fa1f855172bdef9deed5ac5625a74ee5a50f03
- app/toolchain.json: bab19893b11d4cc733784eccfa406974309557259641e25bb9fe09ee9b9ab81b
- port_static_matrix.py: 59eeeee274e4a35f9f650cf6b7063a366aa98fd248e1412662c0a3985181092e

Сборка: lmx-dev sandbox-build, cwd p02/app, completed, passed; журнал build2/lmx_dev/runs/sandbox-builds/20261129-060746-6b6697191a6b/output.log.
Сравнение: lmx-dev sandbox-build, cwd p02, completed, passed; журнал build2/lmx_dev/runs/sandbox-builds/20261129-060937-77e3356b9274/output.log. Результаты: p02/receipts/static-matrix-results.json; журналы случаев: p02/matrix/<случай>/logs/.

## Результаты: 26 случаев, все PASS

Проверено для каждого случая: код выхода (равен эталону и ожидаемому), stdout побайтно, отчёт `static_report.json` побайтно после замены значения `generated_utc` на `T`. Для отказа записи отчёта stdout пуст у обеих сторон.

| Случай | Что меняется во входе | Код старый / новый | stdout, байт | отчёт, байт (после замены времени) |
|---|---|---|---|---|
| ok | без изменений | 0 / 0 | 173 | 2947 |
| storage_missing | `PORT_COVERAGE_STORAGE.md`: `examples/storage_cases.lmx` → `examples/missing.lmx` (отказ из инструкции) | 1 / 1 | 250 | 3024 |
| unfinished | незакрытая кавычка в src/anchors.lmx | 1 / 1 | 245 | 3019 |
| tab | табуляция в начале src/api.lmx | 1 / 1 | 213 | 2987 |
| blank_nested | пустая строка и отступ после неё | 1 / 1 | 389 | 3163 |
| indent2 | отступ из двух пробелов | 1 / 1 | 297 | 3071 |
| dedent | переход на два уровня без отсекателя | 1 / 1 | 248 | 3022 |
| unmatched | лишняя `)` | 1 / 1 | 219 | 2993 |
| unfinished_delim | незакрытая `(` | 1 / 1 | 225 | 2999 |
| sync | `synchronized(x)` | 1 / 1 | 224 | 2998 |
| dup_root | повтор существующего корня | 1 / 1 | 231 | 3005 |
| dup_mapnil | `const: @: MapNil` в двух файлах | 1 / 1 | 269 | 3043 |
| undefined | неизвестное имя `MapNoSuchName` | 1 / 1 | 250 | 3024 |
| path_step | `owner\zz_missing` | 1 / 1 | 262 | 3036 |
| path_step_child | `owner\<дочернее имя>` (не найдено у владельца) | 1 / 1 | 256 | 3030 |
| link_missing | `[gone](no_such_file.md)` | 1 / 1 | 230 | 3004 |
| link_mixed | ссылки: https, якорь, `?q`, `README%2Emd`, апостроф, кавычка, обратная косая | 1 / 1 | 314 | 3088 |
| java_changed | изменён один файл java_original | 1 / 1 | 217 | 2991 |
| java_extra | лишний файл в java_original | 1 / 1 | 235 | 3009 |
| no_manifest | нет `java_original_manifest.json` | 1 / 1 | 388 | 3162 |
| manifest_empty | `files: []` в манифесте | 1 / 1 | 234 | 3008 |
| no_sources | удалены все `.lmx` (пустой `input_sha256`, `{}`) | 1 / 1 | 2408 | 2748 |
| crlf | src/api.lmx с CRLF | 0 / 0 | 173 | 2947 |
| empty_file | пустой src/zz_empty.lmx | 0 / 0 | 173 | 3040 |
| report_readonly | `static_report.json` только для чтения | 1 / 1 | 0 | 2947 |
| by_name | запуск по имени из другого каталога (`cmd /c static_check.exe`, PATH) | 0 / 0 | 173 | 2947 |

Сообщения об ошибках совпали побайтно во всех случаях с отказом, включая кавычку, обратную косую и апостроф в `link_mixed`.

## Отличия и непроверенные режимы

- Время `generated_utc`: порт пишет доли секунды как `.000000` (в Python при нулевых микросекундах поле без доли). В сравнении значение заменено на `T`; формат даты и `+00:00` совпадают.
- Порядок ошибок о первом шаге пути: Python перебирает `set`, порядок зависит от случайного хеша. Порт использует порядок первого появления. В матрице у каждого случая не больше одной такой ошибки.
- Построчное разбиение: порт делит по `\n` после нормализации `\r\n` и `\r`. Python `splitlines()` делит также по `\x0b`, `\x0c`, `\x1c`–`\x1e`, `\x85`, ` `, ` `. В исходниках этих байтов нет (проверено). Не проверено на входах с такими разделителями.
- Не-ASCII: в исходниках один символ (тире в комментарии `src/contracts.lmx`); маскировка побайтовая, это эквивалентно для проверок. Не-ASCII буквы в коде не проверялись.
- Символические ссылки не обходятся (в копии их нет). Существование пути: `os_path_kind` вместо `Path.exists()`; различия возможны только для имён, которые Windows не принимает.
- Процентное кодирование с некорректным UTF-8 в ссылке: Python заменяет байты символом U+FFFD, порт передаёт байты как есть. Не проверено.
- Невалидный UTF-8 в исходнике или ссылке: оба варианта дают отказ с кодом 1; текст сообщения у Python — исключение, у порта — сообщение о чтении. Не проверено.
- Аргументы командной строки: оба скрипта их игнорируют (чтением).
- Отказ записи в большом объёме (диск заполнен) не проверялся.

## Подмена (предложение, решение за Sonnet)

1. Добавить `docs/com.mtk.map/validation/static_check.lm2` (SHA-256 выше) и `static_check.exe` (SHA-256 выше). Exe пишет `static_report.json` рядом с собой, поэтому лежит в `validation`.
2. В `docs/com.mtk.map/validation/README.md`, строка 26: `python docs/com.mtk.map/validation/static_check.py` → `docs/com.mtk.map/validation/static_check.exe`. Других упоминаний команды в документах нет; `docs/com.mtk.map/README.md` команды не содержит, `PORT_COVERAGE_STORAGE.md` ссылается на `examples/storage_cases.lmx`, отказ из инструкции проверен случаем `storage_missing`.
3. `static_check.py` не удалять до приёмки на L3.
4. Проверка после подмены: из корня LMX/ запустить exe; код 0, stdout 173 байта, отчёт `static_report.json` совпадает с отчётом скрипта, кроме `generated_utc`.
5. Возврат: строка 26 README снова `python -X utf8 -B docs/com.mtk.map/validation/static_check.py`.

Основное дерево не менял; не коммитил и не пушил. Копии эталона и matrix/ — только в build2/haiku-ports-20261129/p02/.
