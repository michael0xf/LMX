# Расписка: пункт 3, docs/com.mtk.map/validation/p0_host_oracle.py (уровень L2, промежуточный)

Пункт 3 таблицы `dev/HAIKU_SCRIPT_MIGRATION.md`. Эталон: `2fb3330f2` (по поручению Sonnet). Пункты 1 и 2 закрыты (`ad97d592c`, `690d4f8fd`, `2fb3330f2`).

## Эталон, связка и команды

- Старый скрипт: `docs/com.mtk.map/validation/p0_host_oracle.py`, 146 строк, SHA-256 `f9935300c3bb3d05db9d962de19ab532ec5a8c3460f5153b8ad73e111d275188`.
- Копия эталона: только `git archive 2fb3330f2` (каталог `docs/com.mtk.map`, `tests/parser/current/expectations.json` и шесть фикстур `tests/parser/current/string_mark_*.lmx`, которые скрипт читает). Основное дерево не использовалось.
- Принятая связка: `bb5a088b669eeade42fbbdc86ceb5877d27edf5a` (`toolchain.json`), стадия `build2/coder-grammar-20261127/stage-p0a2-fu-02`, проверка хешей стадии и манифеста пройдена (261 файл).
- Эталонная команда в копии: `python -X utf8 -B docs/com.mtk.map/validation/p0_host_oracle.py`, lmx-dev sandbox-build, completed, passed. Журнал `build2/lmx_dev/runs/sandbox-builds/20261129-063542-a97da12bc175/output.log`. Результат: stdout `{"status": "HOST_ORACLE_PASS", "two_edit_combinations": 10220, "checkpoint_combinations": 4096, "coordinate_fixtures": 6}`, отчёт 1573 байта.

## Сборка без Python

Команды взяты из `application_sandboxes/check_coverage/README.md`: проверка хешей стадии, копия `src` стадии, фронтенд, два прохода бэкенда, gcc. Все шаги через `lmx-dev sandbox-build`, журнал шагов `p03/app/build_p0.log`, журналы шагов `build2/lmx_dev/runs/sandbox-builds/20261129-064431-52cc27d96d19`, `…-064433-1c0c2c8f69ce`, `…-064433-31958ddcde9b`, `…-064434-55bdae00b94d`.

Отличие от README: в список частей добавлен `tools/docs_unicode.lm2` из стадии (таблица десятичных цифр для `\d`, `dt_decimal`). Таблицы не добавлялись — она уже есть в стадии.

- Исходник: `p03/app/p0_host_oracle.lm2`, один файл, SHA-256 `d9f2b9ea26f13111b01316a4006c4802e9ae500d321742675bf096f124e09b10`, 900 строк, 19 функций. Собран сборщиком `assemble_p0.py` (SHA `7ef19347…`) из `p0_core.lm2` (SHA `e882393e…`) и трёх функций, скопированных без изменений из принятого `static_check.lm2` (`byte_at`, `json_out`, `gen_stamp`) и блока платформы. В сборке остаются эти копии и новый код; сборщик не нужен для сборки.
- Исполняемый файл: `p03/app/p0_host_oracle.exe`, SHA-256 `141ba55f39e010bf145515c9d4dfe3ffe1bc85014a6d5cdddbf31a9aabac1030`.

## Что делает порт

Порядок как в скрипте: арифметика двух правок (10220 комбинаций, два утверждения модуля), контрольные точки (4096 комбинаций), разбор `expectations.json` (последний повтор имени побеждает, каждая запись должна иметь строковый `path`), шесть фикстур (координаты, наличие сырого фрагмента, `MIX at N` в `stdout_exact` с `\d` по Unicode-цифрам), затем отчёт `validation/p0_host_report.json` и одна строка stdout. Отчёт пишется только после всех проверок. Поля `runtime` и `not_run` сохранены дословно.

## Контроли и результаты

Матрица `p03/p0_matrix.py`: 41 случай; каждый случай запускается на копии эталона для Python и на копии для порта, сравниваются коды выхода, stdout байт в байт, отчёт байт в байт с маской `generated_utc`, первая строка stderr (только для сведения). Результаты: `p03/matrix/p0-matrix-results.json`; журнал `build2/lmx_dev/runs/sandbox-builds/20261129-064550-1ec7e0103671/output.log`.

- Итог: 40 SAME, 1 DIFF (`lone_surrogate`, см. отличия).
- Штатный вход (`ok`): код 0, stdout 123 байта, отчёт 1573 байта, CRLF, одинаково. Координаты шести фикстур и счётчики совпали.
- Контроль из таблицы (`MIX at 2` → `MIX at 3` в записи `string_mark_empty.lmx`): код 1 у обеих сторон, stdout пуст, отчёт у обеих сторон не записан (совпадает с отчётом копии эталона).
- Время: `generated_utc` с настоящими микросекундами (`…09:45:51.237228+00:00`, `…377562+00:00`), в маске одинаково по формату.

Крайние входы из абзаца `dev/HAIKU_SCRIPT_MIGRATION.md`:
- код выхода каждого отказа равен эталону: 21 отказ, код 1 у обеих сторон; `lone_surrogate` — расхождение (см. отличия);
- кавычка, обратная косая и апостроф в выходных файлах: обратная косая (`backslash_path`, в отчёте `\\`), апостроф в имени каталога (`apostrophe_dir`), кириллица в каталоге (`cyrillic_dir`) — совпали. Кавычка в пути не проверялась: в Windows она не допускается в имени каталога или файла, поэтому не может попасть в `fixture`. В сообщениях порта и Python входные строки не повторяются;
- пустые массивы и объекты: `[]` (`empty_array`), `{}` (`empty_object`), `[{}]` (`empty_entry_object`), `"stdout_exact": ""` (`empty_stdout`), массив строк (`array_of_strings`) — код 1 у обеих сторон;
- запуск по имени из другого каталога: `run_by_name_other_dir` — совпало (Python по пути к файлу скрипта, порт через `cmd /c p0_host_oracle.exe` с PATH);
- неудачная запись отчёта: `report_readonly` — код 1, stdout пуст, отчёт не изменён у обеих сторон;
- поведение Windows: поиск по имени фикстуры регистрозависим (`name_case` — код 1 у обеих сторон), хвостовая косая черта (`trailing_slash_path`), `.` и `..` в пути (`dot_component`, `dotdot_path`), абсолютный путь (`absolute_path`), путь с точкой-компонентом в конце (`dot_component`), NUL в пути (`nul_path`, код 1 у обеих сторон);
- `re.findall` и `\d`: повтор `MIX at x MIX at 2` (`no_digit_then_match`), цифра из Unicode (полноширинная `２`, `fullwidth_digit`; жирная двойка U+1D7D0 вне BMP, `surrogate_digit`), длинные цифры (`huge_digits`), пустой вход без цифр — совпало;
- `splitlines`, `strip`, `\s` и разбор `unquote`: в этом скрипте не используются, проверены не были;
- микросекунды времени: совпало, см. выше.

Входные JSON-случаи, совпавшие с эталоном: дубликат ключа `path` в записи (последний побеждает, `dup_key_in_entry`), дубликат записи с тем же именем (первая неверная запись — побеждает последняя верная, `dup_first_wrong`; последняя неверная — отказ, `dup_last_wrong`), отсутствие `stdout_exact` в лишней записи (`missing_stdout_unrelated`) и в нужной (`missing_stdout_looked`), число вместо `stdout_exact` в лишней записи (`number_stdout_unrelated`), число вместо `path` (`entry_number_path`), объект без `path` (`entry_missing_path`), объект верхнего уровня (`top_object`), BOM в `expectations.json` (`expectations_bom`), невалидный UTF-8 (`expectations_invalid_utf8`), лишние байты после JSON (`expectations_trailing`).

Фикстуры: BOM в начале (`bom_fixture`, совпало), CRLF (`crlf_fixture`, совпало), пустой файл (`empty_fixture`), невалидный UTF-8 (`invalid_fixture`), изменённая строка `a{}b` → `a{}c` (`fixture_token_changed`).

## Отличия и непроверенные режимы

1. `lone_surrogate`: в `stdout_exact` записи `"\ud800 MIX at 2"` (одиночный суррогат). Python принимает строку и находит `MIX at 2`: код 0, отчёт записан. Порт отказывает при декодировании (`dj_string` из стадии не принимает одиночный суррогат), код 1, stdout пуст. Расхождение записано, не исправлено; для исправления нужен отдельный декодер строк, который сохраняет одиночный суррогат.
2. Текст сообщений об отказе: Python печатает traceback, порт — одну строку с именем сбоя (`p0_host_oracle: …`). Код выхода совпадает; строки не совпадают, это ожидаемо и как в пунктах 1 и 2.
3. Ветка `microseconds == 0` (datetime.isoformat без доли): код есть в `gen_stamp`, скопирован из `static_check`; в этой матрице не проверялся — времена всегда с ненулевыми микросекундами.
4. Порядок проверок при нескольких ошибках: Python останавливается на первом утверждении, порт — тоже; какое сообщение первым, может отличаться (в матрице каждый случай даёт одну ошибку).
5. Кавычка в путях и сообщениях: не проверялась (см. выше).
6. Ошибки памяти и очень большие входы: не проверялись. Четыре массива записей выделяются по размеру файла (`dlen + 1` элементов на массив; для `expectations.json` 427104 байта это около 14 МБ суммарно).
7. `dj_string` выделяет буфер размером с остаток файла на каждый вызов; порт сразу копирует результат в буфер точного размера (`p0_member`). Проверено на `expectations.json` 697 записей.
8. Сборка и запуск вне Windows не проверялись.

## Подмена (предложение, решение за Sonnet)

- В `docs/com.mtk.map/validation/`: `p0_host_oracle.lm2` (SHA-256 `d9f2b9ea…`) и `p0_host_oracle.exe` (SHA-256 `141ba55f…`). Скрипт `p0_host_oracle.py` не удалять до приёмки на L3.
- `docs/com.mtk.map/validation/README.md`, строка 28: `python docs/com.mtk.map/validation/p0_host_oracle.py` → `docs/com.mtk.map/validation/p0_host_oracle.exe`. Других упоминаний команды в документах нет; `docs/com.mtk.map/p0/README.md`, строка 307, ссылается на файл скрипта (`../validation/p0_host_oracle.py`) — ссылка остаётся, пока файл не удалён.
- Отчёт `validation/p0_host_report.json` в закоммиченном виде будет перезаписан exe; содержимое совпадает, кроме `generated_utc`.
- `tests/parser/current/expectations.json` не меняется (контроль `MIX at 3` выполнялся только в копии).
- Проверка после подмены: из корня запустить exe; код 0, stdout 123 байта, отчёт совпадает с отчётом скрипта, кроме `generated_utc`.
- Возврат: строка 28 `validation/README.md` снова `python -X utf8 -B docs/com.mtk.map/validation/p0_host_oracle.py`.

Основное дерево не менял; не коммитил и не пушил.
