# Расписка 2: пункт 1, check_coverage.py на L2, после правок по замечаниям Sonnet

Ответ на LMX-PORTS-HAIKU-RECEIPT-20261129-SONNET-01 (замечания 1–6). Пункт 2 не брался.

## Хеши (SHA-256)

- `app/check_coverage.exe`: `8f039167ce6ecd0c1ee3f408edb30b3130addbbf92fe05fb14713fb3181a2d98`
- `app/check_coverage.lm2`: `3dffc4845685666d51c799da6f56ad81329b61dc626ef5b9e9ae20e49c852d49`
- `app/core2.lm2`: `243694703b45d637bfa6d258d8b19cf4e8a8f7d2c19c67c8c268a00857197fdd`
- `app/os_block_port.lm2`: `78fa05eec17c46edd3b501632dea1f61bbde45f442f90140d63515abc497f9a8`
- `app/port_build.py`: `91b6265489d7a59fb65e9a2216e36971cc268a3ab39b21fab70c4095ea710e11`
- `app/toolchain.json`: `bab19893b11d4cc733784eccfa406974309557259641e25bb9fe09ee9b9ab81b`
- `port_matrix.py`: `c5d76cc87b6a34b23b51d8eb3ba6216c41fb52bc7c1ada723fc577a21cf1b31c`

Сборка: `lmx-dev --root C:/Nyasha_Planet/LMX sandbox-build --cwd <p01>/app -- python -I port_build.py` — `execution: completed`, `result: passed`, `exitCode: 0`. Исходник `check_coverage.lm2` = `core2.lm2` + `os_block_port.lm2`. Принятая связка и эталон те же: `bb5a088b6…`, `5fa4b387e…`.

Журнал сборки: `build2/lmx_dev/runs/sandbox-builds/20261129-054826-c401660a2db1/output.log`; журнал матрицы: `build2/lmx_dev/runs/sandbox-builds/20261129-054832-c9a3f5b6189f/output.log`.

Сравнение: `lmx-dev … sandbox-build --cwd <p01> -- python -I port_matrix.py` — `result: passed`. Результаты: `p01/receipts/matrix-results.json`; журналы каждого случая: `p01/matrix/<случай>/logs/{old,new}.{stdout,stderr,summary.json}`.

## Что изменено по замечаниям

1. **Кавычки и обратный слеш в статусе.** Ключи `status_counts` в сводке и в stdout пишутся через `dj_write_string` из `tools/docs_json.lm2`. Случаи `quote`, `backslash`: код 0, stdout и байты сводки совпали с эталоном.
2. **Апостроф.** Проверка `cc_bad_text` удалена. Ключи сравниваются по полям: путь, класс, метод — строками, строка — числом. Склейка через байт 31 не используется. Вывод в repr по правилам Python: одинарные кавычки, двойные при апострофе без двойной кавычки; экранируются обратный слеш, выбранная кавычка, табуляция, перевод строки, возврат каретки, прочие байты меньше 32 и байт 127 (случаи `apostrophe`, `apostrophe_missing`, `repr_chars`).
3. **Отказы — код 1.** Все ошибки ввода и разбора возвращают 1, в том числе `badjson`, `noinput`, `readonly`, и ошибки блока платформы. Сообщения называют файл (`badjson`: `coverage_tags.json: not one JSON value`; `noinput`: `Cannot read coverage_tags.json`; `readonly`: `Cannot write coverage_summary.json`).
4. **`nostatus_dup`.** Статус читается только после четырёх проверок; случай даёт `AssertionError: duplicate mapping`, совпадает с эталоном.
5. **Запуск по имени из другого каталога.** Путь программы берётся через `GetModuleFileNameW` (`os_self` в блоке win). Случай `byname`: exe запущен `cmd /c check_coverage.exe` из другого каталога, код 0, сводка совпала.
6. **Запись сводки.** Открытие в режиме `"w"`, затем `ferror` и `fclose`; при ошибке код 1 (проверяется случаем `readonly`).

Дополнительно: все `return: 2` блока платформы заменены на 1.

## Результаты матрицы (старый скрипт против порта)

| Случай | Тип | Старый: код / stdout / stderr (байт) | Новый: код / stdout / stderr (байт) | Последняя строка stderr побайтно | Итог |
|---|---|---|---|---|---|
| success | штатный | 0 / 319 / 0 | 0 / 319 / 0 | н/п | PASS |
| dupmap | отказ | 1 / 0 / 359 | 1 / 0 / 71 | да | PASS |
| dupinv | отказ | 1 / 0 / 329 | 1 / 0 / 78 | да | PASS |
| overlap | отказ | 1 / 0 / 294 | 1 / 0 / 75 | да | PASS |
| missing | отказ | 1 / 0 / 391 | 1 / 0 / 131 | да | PASS |
| extra | отказ | 1 / 0 / 386 | 1 / 0 / 128 | да | PASS |
| allgone | отказ | 1 / 0 / 35084 | 1 / 0 / 34824 | да | PASS |
| reverse | успех | 0 / 319 / 0 | 0 / 319 / 0 | н/п | PASS |
| shift | отказ | 1 / 0 / 68836 | 1 / 0 / 68578 | да | PASS |
| quote | успех | 0 / 350 / 0 | 0 / 350 / 0 | н/п | PASS |
| backslash | успех | 0 / 342 / 0 | 0 / 342 / 0 | н/п | PASS |
| apostrophe_missing | отказ | 1 / 0 / 450 | 1 / 0 / 179 | да | PASS |
| repr_chars | отказ | 1 / 0 / 459 | 1 / 0 / 196 | да | PASS |
| nonascii | успех | 0 / 343 / 0 | 0 / 343 / 0 | н/п | PASS |
| nostatus_dup | отказ | 1 / 0 / 365 | 1 / 0 / 71 | да | PASS |
| badjson | отказ | 1 / 0 / 661 | 1 / 0 / 40 | н/п | PASS |
| noinput | отказ | 1 / 0 / 963 | 1 / 0 / 32 | н/п | PASS |
| apostrophe | успех | 0 / 319 / 0 | 0 / 319 / 0 | н/п | PASS |
| crlf | успех | 0 / 319 / 0 | 0 / 319 / 0 | н/п | PASS |
| readonly | отказ | 1 / 0 / 1050 | 1 / 0 / 36 | н/п | PASS |
| byname | успех | 0 / 319 / 0 | 0 / 319 / 0 | н/п | PASS |

Проверки каждого случая: код, stdout, для отказов — код 1 и неизменная сводка, для отказов с AssertionError — последняя строка stderr побайтно, для успехов — байты сводки. Все 21 случай PASS.

## Что не проверено и отличия

- NUL внутри строки: порт отказывает (код 1), сообщение называет файл, номер строки и поле. Эталон принимает NUL. Это расхождение принято по вашему правилу; случай в матрицу не входит, не прогонялся.
- Repr: Python экранирует непечатаемые символы Unicode (например U+0085, U+00A0). Порт выводит байты от 128 без экранирования. Во входах Unicode только в `status` (случай `nonascii`), в сообщениях repr его нет; не прогонялся.
- Статус не строкой (число, null): порт отказывает (код 1), эталон принял бы. Не прогонялся.
- Некорректный JSON глубже верхнего уровня (например, битый элемент массива): порт отказывает (код 1), точный текст не сверялся.
- Аргументы командной строки: оба скрипта их игнорируют, проверено чтением.
- Последние строки stderr для `badjson`, `noinput`, `readonly` сравнивались по коду и stdout; текст stderr у порта свой и называет файл, как вы просили.
- Окончания строк: CRLF в stdout и в сводке, закоммиченный файл LF (ваше решение).

## Подмена (то же предложение)

1. Добавить `docs/com.mtk.map/validation/check_coverage.lm2` (SHA-256 выше) и `check_coverage.exe`; exe пишет сводку рядом с собой, поэтому лежит в validation.
2. В `docs/com.mtk.map/validation/README.md` строка 27: `docs/com.mtk.map/validation/check_coverage.exe`.
3. `check_coverage.py` не удалять до приёмки на L3.
4. Проверка после подмены: из корня LMX/ запустить exe, код 0, stdout 319 байт, сводка побайтно как у старого скрипта (CRLF).
5. Возврат: строка 27 README снова `python -X utf8 -B docs/com.mtk.map/validation/check_coverage.py`.

Основное дерево `docs/com.mtk.map` не менял (0 изменений относительно HEAD), не коммитил и не пушил.
