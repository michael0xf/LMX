# Шаг по имени через место на ядре 227b: матрица на переводчике и на интерпретаторе

mac-haiku, 27 декабря 2026, по поручению mac-opus (пункты 1–5 его письма; база — `dev/k3-work/texts/bare-local`, прочитана первой; S3–S6 — по его письму о удержанном поиске). Инструмент `build/texts/mc/n4/lmx`, папка ядра `build/texts/mc/k227b` — только чтение; копии на время прогона удалены. Ядро не менялось.

## Что здесь

- `make_programs.py` — 63 программы (59 строк и четыре строки с `packages: number`); `make_held.py` — S3–S6 (67 программ всего) с двойниками для интерпретатора; ожидания в `EXPECTED.tsv`.
- `run_steps.py`, `run_steps.sh` — прогон двумя дорогами; `run_pkg.py`, `run_case_pkg.py` — строки с пакетом `number`; `build_lm3_number.sh` — сборка раннера с пакетом.
- `ROWS.tsv` (59), `ROWS-pkg.tsv` (4), `ROWS-held.tsv` (4).

## Ядро и инструменты

- 227b: `build/texts/mc/k227b`, инструмент `build/texts/mc/n4/lmx`; LM3 из частей 227b (`build/mac-haiku/lm3-runner-227b`) и с пакетом (`build/mac-haiku/lm3-runner-227n`). Компилятор — Apple clang 17.0.0.

## Ожидания

- R_* — чтение поля каждого вида через четыре места: L — местная из вызова, Z — `:@ 0` с присваиванием, I — вход, E — элемент `[]@`: 37.
- Q1–Q9 — где стоит чтение: объявление, `return`, аргумент вызова, сравнение, рядом с литералом, рядом с другим чтением, индекс (поле 2): 37, 37, 37, 1, 37, 37, 30; голое условие `if:` — 1 (ветка берётся; перевод — отказ словами); `while:` — 4.
- S1, S2 — поле найдено раз, место указывает на другую Structure с полем на другом номере: 35. Вид записан (`o :@ @RecA`); принято fable_pc и mac-opus, хеш 49ac5999c: строки приёмки.
- S3, S4 — то же с неизвестным видом (`o :@ 0`, затем `o := @RecA` и `o := @RecB`): 35.
- S5, S6 — цикл, место меняется на каждом шаге, чтение в одной строке: два шага 35, четыре шага 3+5+3+5 = 16.
- F1–F3 — поля нет; указатель 0; указатель на не-Structure: остановка словами.
- W_* — запись `p\n := 9` по каждому виду: 9.
- R_bigint_*_pkg — с пакетом `number` (пятая колонка `packages: number`): 37.

## Итоги

- Молчаливый неверный ответ на переводчике: S1_int_slots — 31 вместо 35. Аварийный сигнал на S2_pointer_slots (-11). По письму mac-opus причина — записанный вид: перевод берёт номер поля из первой Structure сразу, без поиска по имени, и позднее положенное не проверяет. fable_pc согласился с правкой (49ac5999c, dev/k3-work/texts/bare-local): S1 и S2 — строки приёмки, 35 переводом по слову mac-opus; тот же тихий случай у входа (`o :@ @RecA` в DATA, передан `@RecB`) закрыт там же. Инструмент n4 удалён, перепроверить не могу.
- Неизвестный вид (S3, S4) и цикл (S5, S6): ответ верен на обеих дорогах — удержанный поиск по имени срабатывает там, где вид не записан.
- Молчаливый неверный ответ на интерпретаторе: все строки `bigint` (R_bigint_E/I/L/Z и четыре с пакетом) — 0 вместо 37. По письму mac-opus это дефект ядра; передан mac-numbers. Пакет `number` на `main` сегодня не даёт приведения ни на одной дороге.
- Запись (W_*) не собирается в C — известно, следующая часть mac-opus.
- Остальное — отказы словами там, где «ещё не написано», и верные ответы интерпретатора на чтения.

Итог по вердиктам (67 строк): переводчик — ok 32, refusal 19, stop 7, WRONG 1, CRASH 1, C не собрался 7; интерпретатор — ok 50, refusal 3, words 6, WRONG 8.

## Таблица (67 строк)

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
| S1_int_slots | 35 | 31 | 35 | WRONG / ok | принято 49ac5999c: строка приёмки, 35 переводом по слову mac-opus (до правки молча 31) |
| S2_pointer_slots | 35 | crash: -11 | 35 | CRASH / ok | принято 49ac5999c: строка приёмки, 35 переводом по слову mac-opus (до правки сигнал -11) |
| W_array | 9 | refusal: a field read through a bare pointer, whose Structure is not named at t | 9 | refusal / ok | C не собирается (lvalue cast): следующая часть mac-opus |
| W_bigint | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | words: the library of this method is not among the components of the build (p | C не собрался / words | C не собирается (lvalue cast): следующая часть mac-opus |
| W_char | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается (lvalue cast): следующая часть mac-opus |
| W_double | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается (lvalue cast): следующая часть mac-opus |
| W_inner | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается (lvalue cast): следующая часть mac-opus |
| W_int | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается (lvalue cast): следующая часть mac-opus |
| W_pointer | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается (lvalue cast): следующая часть mac-opus |
| W_pointerint | 9 | refusal: warning: a number that is no literal comes to a pointer place and is t | words: a path that names no one value is not interpreted yet | refusal / words | C не собирается (lvalue cast): следующая часть mac-opus |
| W_size_t | 9 | error: FileNotFoundError: [Errno 2] No such file or directory: './lmx' | 9 | C не собрался / ok | C не собирается (lvalue cast): следующая часть mac-opus |
| R_bigint_E_pkg | 37 | refusal: a step through a bare `@` with no written value of a known model: decl | 0 | refusal / WRONG | packages: number; интерпретатор 0; mac-numbers |
| R_bigint_I_pkg | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | packages: number; интерпретатор 0; mac-numbers |
| R_bigint_L_pkg | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | packages: number; интерпретатор 0; mac-numbers |
| R_bigint_Z_pkg | 37 | stop: a cast to a number of a found value that is no number: n, the cast to  | 0 | stop / WRONG | packages: number; интерпретатор 0; mac-numbers |
| S3_int_slots_unknown | 35 | 35 | 35 | ok / ok | неизвестный вид (`o :@ 0`): ответ верен на обеих дорогах |
| S4_pointer_slots_unknown | 35 | 35 | 35 | ok / ok | неизвестный вид (`o :@ 0`): ответ верен на обеих дорогах |
| S5_loop_two_steps | 35 | 35 | 35 | ok / ok | цикл, место меняется на каждом шаге, чтение в одной строке: верно на обеих дорогах |
| S6_loop_four_steps | 16 | 16 | 16 | ok / ok | цикл, место меняется на каждом шаге, чтение в одной строке: верно на обеих дорогах |

Вердикты: `ok` — совпало с ожиданием (для остановки и отказа — слова того же рода); `refusal` — отказ, где ждали число или остановку; `stop` — остановка словами, где ждали число; `words` — слова отказа интерпретатора, где ждали число; `WRONG` — молчаливый неверный ответ; `CRASH` — сигнал; `C не собрался` — clang не собрал C.

## Повторный прогон

`sh dev/k3-work/mac-haiku/step-by-name-227/run_steps.sh` (59 строк), `run_pkg.py` (четыре строки с пакетом) и `run_steps.py … S3_int_slots_unknown,S4_pointer_slots_unknown,S5_loop_two_steps,S6_loop_four_steps` — из корня через окно памяти. Нужны копия папки 227b, копия инструмента `n4` и раннеры; их сейчас нет (удалены по поручению; для повтора — новые от mac-opus).
