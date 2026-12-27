# Шаг по имени через место на ядре 227b: матрица на переводчике и на интерпретаторе

mac-haiku, 27 декабря 2026, по поручению mac-opus (пункты 1–5 его письма; база — `dev/k3-work/texts/bare-local`, прочитана первой). Инструмент `build/texts/mc/n4/lmx`, папка ядра `build/texts/mc/k227b` — только чтение; копии на время прогона удалены. Ядро не менялось.

## Что здесь

- `make_programs.py` — 63 программы (59 строк и четыре строки с `packages: number`) с двойниками для интерпретатора; ожидания в `EXPECTED.tsv`.
- `run_steps.py`, `run_steps.sh` — прогон 59 строк двумя дорогами; `run_pkg.py` и `run_case_pkg.py` — четыре строки с пакетом.
- `build_lm3_number.sh` — сборка раннера с пакетом `number` (копия сборки с `PKGS="crypto json number"`).
- `ROWS.tsv` (59 строк), `ROWS-pkg.tsv` (4 строки с пакетом).

## Ядро и инструменты

- 227b: `build/texts/mc/k227b`, инструмент `build/texts/mc/n4/lmx`; LM3 из частей 227b (`build/mac-haiku/lm3-runner-227b`, раннер 340d114cf) и с пакетом (`build/mac-haiku/lm3-runner-227n`). Компилятор — Apple clang 17.0.0.

## Ожидания

- R_* — чтение поля каждого вида через четыре места: L — местная из вызова, Z — `:@ 0` с присваиванием, I — вход, E — элемент `[]@`: 37.
- Q1–Q9 — где стоит чтение: объявление 37, `return` 37, аргумент вызова 37, сравнение 1, рядом с литералом 37, рядом с другим чтением 37, индекс `xs[поле]` (поле 2) 30, голое условие `if:` — 1 (ветка берётся; по письму mac-opus перевод — отказ словами), `while:` 4.
- S1, S2 — поле найдено раз, место указывает на другую Structure с тем же полем на другом номере: 35.
- F1–F3 — поля нет; указатель 0; указатель на не-Structure: остановка словами.
- W_* — запись `p\n := 9` по каждому виду: 9.
- R_bigint_*_pkg — с пакетом `number` (пятая колонка `packages: number`): 37.

## Итоги

- Молчаливый неверный ответ на переводчике: S1_int_slots — 31 вместо 35. Второе чтение после перехода места взяло поле `pad` второй Structure: смещение поля взято от первой. Переводчик проверен дважды, результат тот же. Сообщено mac-opus сразу.
- Молчаливый неверный ответ на интерпретаторе: все строки `bigint` (R_bigint_E/I/L/Z и четыре с пакетом) — 0 вместо 37. По письму mac-opus это дефект ядра, не связанный с шагом по имени; передан mac-numbers. Пакет `number` на `main` сегодня не даёт приведения ни на одной дороге (переводчик с пакетом: те же слова; интерпретатор с пакетом: 0).
- Авария: S2_pointer_slots — переводчик падает сигналом SIGSEGV (-11) на том же переходе.
- Запись (W_*) не собирается в C: `lvalue casts are not supported` (W_int, проверено).
- Остальное — отказы словами там, где «ещё не написано», и верные ответы интерпретатора на чтения. Переводчик: верные ответы на L, Z и I для большинства видов; на E — отказ словами.

Итог по вердиктам: переводчик — ok 28, refusal 19, stop 7, WRONG 1, CRASH 1, C не собрался 7; интерпретатор — ok 46, refusal 3, words 6, WRONG 8.

## Таблица (63 строки)

| программа | ожидание | переводчик | интерпретатор | вердикт (переводчик / интерпретатор) | пометка |
|---|---|---|---|---|---|
| F1_field_absent | stop | stop: the record that the pointer aims at has no field of this name: missing | words: a path that names no one value is not interpreted yet | ok / refusal | переводчик останавливается словами; интерпретатор — отказ словами |
| F2_null_pointer | stop | stop: a dereference of a null pointer | words: a dereference of a null pointer | ok / refusal | переводчик останавливается словами; интерпретатор — отказ словами |
| F3_scalar_pointer | stop | stop: the record that the pointer aims at has no field of this name: n | words: a path through a pointer to no Structure is not interpreted yet | ok / refusal | переводчик останавливается словами; интерпретатор — отказ словами |
| Q1_declaration | 37 | 37 | 37 | ok / ok |  |
| Q2_return | 37 | 37 | 37 | ok / ok |  |
| Q3_call_argument | 37 | 37 | 37 | ok / ok |  |
| Q4_comparison | 1 | 1 | 1 | ok / ok |  |
| Q5_beside_literal | 37 | 37 | 37 | ok / ok |  |
| Q6_beside_read | 37 | 37 | 37 | ok / ok |  |
| Q7_index | 30 | refusal: an operation whose operands only a conversion joins xs[ / in Probe\run | 30 | refusal / ok |  |
| Q8_condition | 1 | stop: a value read through a step by name is not written yet: n | 1 | stop / ok | ветка верна (1); перевод — отказ словами «ещё не написано» |
| Q9_while | 4 | 4 | 4 | ok / ok |  |
| R_array_E | 37 | refusal: An index of a member of a path is not written yet. n[ / in Probe\run / | 37 | refusal / ok |  |
| R_array_I | 37 | refusal: a field read through a bare pointer, whose Structure is not named at t | 37 | refusal / ok |  |
| R_array_L | 37 | refusal: a field read through a bare pointer, whose Structure is not named at t | 37 | refusal / ok |  |
| R_array_Z | 37 | refusal: a field read through a bare pointer, whose Structure is not named at t | 37 | refusal / ok |  |
| R_bigint_E | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 0 | refusal / WRONG | интерпретатор 0 (пакет number не подключён); mac-numbers |
| R_bigint_I | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | интерпретатор 0 (пакет number не подключён); mac-numbers |
| R_bigint_L | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | интерпретатор 0 (пакет number не подключён); mac-numbers |
| R_bigint_Z | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | интерпретатор 0 (пакет number не подключён); mac-numbers |
| R_char_E | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 37 | refusal / ok |  |
| R_char_I | 37 | 37 | 37 | ok / ok |  |
| R_char_L | 37 | 37 | 37 | ok / ok |  |
| R_char_Z | 37 | 37 | 37 | ok / ok |  |
| R_double_E | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 37 | refusal / ok |  |
| R_double_I | 37 | 37 | 37 | ok / ok |  |
| R_double_L | 37 | 37 | 37 | ok / ok |  |
| R_double_Z | 37 | 37 | 37 | ok / ok |  |
| R_inner_E | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 37 | refusal / ok |  |
| R_inner_I | 37 | 37 | 37 | ok / ok |  |
| R_inner_L | 37 | 37 | 37 | ok / ok |  |
| R_inner_Z | 37 | 37 | 37 | ok / ok |  |
| R_int_E | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 37 | refusal / ok |  |
| R_int_I | 37 | 37 | 37 | ok / ok |  |
| R_int_L | 37 | 37 | 37 | ok / ok |  |
| R_int_Z | 37 | 37 | 37 | ok / ok |  |
| R_pointer_E | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 37 | refusal / ok |  |
| R_pointer_I | 37 | 37 | 37 | ok / ok |  |
| R_pointer_L | 37 | 37 | 37 | ok / ok |  |
| R_pointer_Z | 37 | 37 | 37 | ok / ok |  |
| R_pointerint_E | 37 | refusal: a computed step after a step that runs Rec / in Probe\run / tool: exit | words: a computed step after a step that runs is not interpreted yet | refusal / words |  |
| R_pointerint_I | 37 | refusal: A name that is not declared here is not written yet. n / in Get\take / | words: a name that no place of the method has is not interpreted yet | refusal / words |  |
| R_pointerint_L | 37 | refusal: A name that is not declared here is not written yet. n / in Probe\run  | words: a name that no place of the method has is not interpreted yet | refusal / words |  |
| R_pointerint_Z | 37 | refusal: A name that is not declared here is not written yet. n / in Probe\run  | words: a name that no place of the method has is not interpreted yet | refusal / words |  |
| R_size_t_E | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 37 | refusal / ok |  |
| R_size_t_I | 37 | 37 | 37 | ok / ok |  |
| R_size_t_L | 37 | 37 | 37 | ok / ok |  |
| R_size_t_Z | 37 | 37 | 37 | ok / ok |  |
| S1_int_slots | 35 | 31 | 35 | WRONG / ok | молчаливый неверный ответ на переводчике: смещение поля взято от первой Structure |
| S2_pointer_slots | 35 | crash: -11 | 35 | CRASH / ok | переводчик падает сигналом SIGSEGV (-11) на том же переходе |
| W_array | 9 | refusal: a field read through a bare pointer, whose Structure is not named at t | 9 | refusal / ok | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| W_bigint | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | words: the library of this method is not among the components of the build (p | C не собрался / words | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| W_char | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| W_double | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| W_inner | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| W_int | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| W_pointer | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| W_pointerint | 9 | refusal: warning: a number that is no literal comes to a pointer place and is t | words: a path that names no one value is not interpreted yet | refusal / words | переводчик: предупреждение о числе без литерала и отказ |
| W_size_t | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается: lvalue cast в присваивании (проверено на W_int) |
| R_bigint_E_pkg | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 0 | refusal / WRONG | packages: number; интерпретатор 0; mac-numbers |
| R_bigint_I_pkg | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | packages: number; интерпретатор 0; mac-numbers |
| R_bigint_L_pkg | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | packages: number; интерпретатор 0; mac-numbers |
| R_bigint_Z_pkg | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | packages: number; интерпретатор 0; mac-numbers |

Вердикты: `ok` — совпало с ожиданием (для остановки и отказа — любые слова того же рода); `refusal` — отказ, где ждали число или остановку; `stop` — остановка словами, где ждали число; `words` — слова отказа интерпретатора, где ждали число; `WRONG` — молчаливый неверный ответ; `CRASH` — сигнал; `C не собрался` — clang не собрал C.

## Повторный прогон

`sh dev/k3-work/mac-haiku/step-by-name-227/run_steps.sh` (59 строк) и `python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_pkg.py …` (четыре строки с пакетом) — из корня через окно памяти. Нужны копия папки 227b, копия инструмента `n4` и раннеры: их сейчас нет (удалены по поручению; для повтора — новые от mac-opus).
