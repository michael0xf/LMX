# Расписка: пункт 1, docs/com.mtk.map/validation/check_coverage.py (уровень L2, промежуточный)

Request ID: LMX-PORTS-HAIKU-RECEIPT-20261129-SONNET-01 (ответ на него).

- Пункт и старый путь: 1, `docs/com.mtk.map/validation/check_coverage.py`.
- Git SHA эталона: `5fa4b387e1152c1849952a19c83b25d979872796`; `docs/com.mtk.map` без изменений до HEAD `f8f843f29` (проверено).
- Принятая связка: `bb5a088b669eeade42fbbdc86ceb5877d27edf5a` (stage `coder-grammar-20261127/stage-p0a2-fu-02`, 18 закреплённых файлов и манифест проверены по SHA-256; расхождений нет).
- Уровень: L2 (промежуточный, решение codex `c3d04e800`). Цепочка: как в примере SBCL (`frontend` → `backend` ×2 → gcc). Только существующие операции: `sha256_bytes`, `dj_*`, `file_read`, `os_file_open`, `txt_*`.
- Сборка: `lmx-dev --root C:/Nyasha_Planet/LMX sandbox-build --cwd <p01>/app -- python -I port_build.py`, журнал `build2/lmx_dev/runs/sandbox-builds/…` (последний прошедший прогон). Исполняемый файл: `app/check_coverage.exe`, SHA-256 `3be32bf650e7e9dcfb7a6a26345d89b148981991f1d3697dcfa7eba0819ea63e`.
- Команды и рабочие каталоги:
  - старый: `python -X utf8 -B docs/com.mtk.map/validation/check_coverage.py` в `cases/<случай>/old`;
  - новый: `docs/com.mtk.map/validation/check_coverage.exe` в `cases/<случай>/new`.
  - Входы для каждого случая — копии `ref/` (git archive `5fa4b387e`), в случаях отказа изменена одна запись (см. ниже).

## Результаты

| Случай | Старый: код / stdout / stderr (байт) | Новый: код / stdout / stderr (байт) | Сводка | Последняя строка stderr совпала | Итог |
|---|---|---|---|---|---|
| success | 0 / 319 / 0 | 0 / 319 / 0 | совпадают; перезаписана (успешный прогон) | да | PASS |
| dup_storage | 1 / 0 / 363 | 1 / 0 / 71 | совпадают; без изменений | да | PASS |
| dup_inventory | 1 / 0 / 335 | 1 / 0 / 78 | совпадают; без изменений | да | PASS |
| overlap | 1 / 0 / 293 | 1 / 0 / 75 | совпадают; без изменений | да | PASS |
| missing | 1 / 0 / 390 | 1 / 0 / 131 | совпадают; без изменений | да | PASS |
| extra | 1 / 0 / 385 | 1 / 0 / 128 | совпадают; без изменений | да | PASS |

Последние строки stderr (побайтно совпали со старым скриптом):
- `dup_storage`: `AssertionError: duplicate mapping`
- `dup_inventory`: `AssertionError: duplicate inventory item`
- `overlap`: `AssertionError: overlapping ownership`
- `missing`: `AssertionError: {'missing': [('com/mtk/map/Array.java', 'Array', '<init>', 42)], 'extra': []}`
- `extra`: `AssertionError: {'missing': [], 'extra': [('com/mtk/map/Nope.java', 'Nope', 'absent', 1)]}`

Контроли по правилу Sonnet: код выхода 1, пустой stdout, неизменный `coverage_summary.json`, последняя строка stderr. Строки traceback выше неё исключены из сравнения.

## Журналы

- Прогон сравнения: `p01/compare-run.txt`, sandbox-журнал `build2/lmx_dev/runs/sandbox-builds/20261129-053921-848a67d432ae/output.log`.
- Результаты: `p01/receipts/results.json` (все поля, хеши stdout, сводки и последние строки stderr).
- По случаям: `p01/cases/<случай>/logs/{old,new}.{stdout,stderr,summary.json}`.
- Память: `p01/mem.log` (выборки свободной памяти во время прогонов).

## Отличия и непроверенные режимы

- Окончания строк: эталон на Windows пишет CRLF, порт пишет CRLF в stdout и в сводку (`os_file_open(..., "w")`, текстовый режим). Закоммиченный файл остаётся LF; это решение Sonnet, не нормализация с моей стороны.
- Traceback: Python печатает полный traceback, порт — заголовок и итоговую строку. Итоговая строка совпадает побайтно.
- Входы: все три JSON содержат только ASCII. Порт отказывает (код 2) при NUL, апострофе, обратном слеше и управляющих байтах в полях ключа — их в штатных входах и контрольных случаях нет (штатный вход прошёл с кодом 0).
- Не проверено: некорректный JSON и отсутствующие ключи (порт выдаёт свой код 2, Python — traceback; в этих случаях совпадения нет и не требовалось); аргументы командной строки (оба скрипта их игнорируют, проверено чтением, не прогоном).
- Другие три контроля (static_check, p0_host_oracle и т. п.) не запускались.
- В ходе работы первые прогоны давали `resourceLimit`: порт выделял ~545 КБ на каждую декодированную строку и не освобождал её. Исправлено (освобождение после использования), монитор памяти в выводе не виноват.
- Уровень L3: по плану `next_core_tasks_v3.md` §2.2 (`f8f843f29`) файловый ввод-вывод и аргументы на L3 ещё не приняты (шаги 1–3 запланированы). Оставшаяся работа: перенос на L3 после приёмки §2.2, приёмка на L3 — этап 2 плана v3.

## Подмена (предложение, решение за Sonnet)

1. Добавить `docs/com.mtk.map/validation/check_coverage.lm2` (исходник, сборка `core.lm2` + блок платформы, SHA-256 `b882ab8997f03ce83bcfc055d015e92e472490cccbfeb8ac4a7adbdef436638d`).
2. Добавить `docs/com.mtk.map/validation/check_coverage.exe` (SHA-256 `3be32bf650e7e9dcfb7a6a26345d89b148981991f1d3697dcfa7eba0819ea63e`). Программа пишет сводку рядом с собой, поэтому exe должен лежать в каталоге validation.
3. В `docs/com.mtk.map/validation/README.md`, строка 27: заменить `python docs/com.mtk.map/validation/check_coverage.py` на `docs/com.mtk.map/validation/check_coverage.exe` (запуск из корня LMX/).
4. `check_coverage.py` не удалять до приёмки на L3 (возврат — восстановить строку 27).
5. Сборку (`port_build.py`, `toolchain.json`) при желании положить в dev/ — отдельное решение.

Проверка после подмены: из корня LMX/ запустить `docs/com.mtk.map/validation/check_coverage.exe`; код 0, stdout 319 байт; байты `coverage_summary.json` совпадают с выводом старого скрипта (CRLF).

Возврат: восстановить строку 27 README на `python -X utf8 -B docs/com.mtk.map/validation/check_coverage.py`.

Сам не коммитил и не пушил; основное дерево `docs/com.mtk.map` не менял (0 изменений относительно HEAD).
