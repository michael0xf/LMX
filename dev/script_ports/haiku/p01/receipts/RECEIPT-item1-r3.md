# Расписка 3: пункт 1, check_coverage.py на L2, после замечания по пустой таблице

Ответ на LMX-PORTS-HAIKU-RECEIPT-20261129-SONNET-01 (замечание: пустой status_counts; записать одиночный суррогат и дробную или знаковую line). Пункт 2 не брался.

## Хеши (SHA-256)

- app/check_coverage.exe: aa2088e2daad73a1fffae552dc2cce020bcbf71eee98c0596be7090e14eb6cc4
- app/check_coverage.lm2 (= core2.lm2 + os_block_port.lm2): 3eaa3e2507c01079f8e30ec0f08e34b24235d6b6e4eaa3907f610a3c26db54a1
- app/core2.lm2: 80eaf2239bedb715fdd74b97c1626d6dc48f9da0abb8ddc40f1334aaa589b484
- app/os_block_port.lm2: 78fa05eec17c46edd3b501632dea1f61bbde45f442f90140d63515abc497f9a8
- app/port_build.py: 91b6265489d7a59fb65e9a2216e36971cc268a3ab39b21fab70c4095ea710e11
- app/toolchain.json: bab19893b11d4cc733784eccfa406974309557259641e25bb9fe09ee9b9ab81b
- port_matrix.py: 58b5195865503f72c12b44bc8c25c1ad7dbacf0cbff99a5853ffe428e5b0802c

Сборка: lmx-dev sandbox-build, cwd p01/app, completed, passed. Журнал: build2/lmx_dev/runs/sandbox-builds/20261129-055319-dedfa07b9422/output.log.
Матрица: lmx-dev sandbox-build, cwd p01, completed, passed. Журнал: build2/lmx_dev/runs/sandbox-builds/20261129-055328-1741137c61ee/output.log. Результаты: p01/receipts/matrix-results.json; журналы случаев: p01/matrix/<случай>/logs/.

## Что изменено

1. Пустая таблица статусов. При нулевом числе статусов cc_report печатает одной строкой `"status_counts": {}` (с запятой в сводке, без запятой в stdout). Случай empty_all: stdout 189 байт у эталона и у порта, байты stdout и сводки совпали, код 0.

## Результаты матрицы

22 случая, все PASS. Новый случай: empty_all. Предыдущие 21 случай: как в расписке 2, с теми же проверками (код, stdout, последняя строка stderr для AssertionError, байты сводки для успехов, неизменная сводка для отказов).

## Расхождения, принятые по вашему решению (записаны, не исправлялись)

- Одиночный суррогат в status: порт не пишет сводку (статус не проходит проверку строки, код 1, прежняя сводка сохраняется). Эталон код 1 и обрезает сводку до ошибки кодирования, сводка пустая. По вашему решению принято; в матрице не прогонялось, так как случай описан вами.
- Line с дробной частью или знаком (1.5, -1, 1e3): порт отклоняет (код 1, сообщение называет файл, строку и поле). Эталон принял бы такие значения. По вашему решению записано; в матрице не прогонялось.
- NUL внутри строки: порт отказывает (код 1), эталон принимает. Не прогонялось.
- Непечатаемые символы Unicode от 128 в repr не экранируются. Не прогонялось.
- Статус не строкой (число, null): порт отказывает (код 1). Не прогонялось.
- Аргументы командной строки: оба скрипта их игнорируют (проверено чтением).

## Подмена (то же предложение)

1. Добавить docs/com.mtk.map/validation/check_coverage.lm2 (SHA-256 выше) и check_coverage.exe (exe пишет сводку рядом с собой, лежит в validation).
2. В docs/com.mtk.map/validation/README.md строка 27: docs/com.mtk.map/validation/check_coverage.exe.
3. check_coverage.py не удалять до приёмки на L3.
4. Проверка после подмены: из корня LMX/ запустить exe, код 0, stdout 319 байт, сводка побайтно как у старого скрипта (CRLF).
5. Возврат: строка 27 README снова `python -X utf8 -B docs/com.mtk.map/validation/check_coverage.py`.

Основное дерево docs/com.mtk.map не менял (0 изменений относительно HEAD). Не коммитил и не пушил.

## Сбой в моей работе (для ясности)

В одной команде пустая переменная пути записала файл matrix-run.txt в корень Git Bash, то есть в C:/Git. Файл удалён. Этот сбой не затронул ваши папки: сборка 05:50 в p01-app-r2 выполнена вашим запуском, не моим.
