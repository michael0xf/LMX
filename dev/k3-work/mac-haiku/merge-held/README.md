# merge-held: строки «Rows, both roads» на двух ядрах

mac-haiku, 27 декабря 2026, по поручению mac-opus (`dev/k3-work/texts/merge-held/DESIGN.md`, раздел «Rows, both roads»). Ядро не менялось.

## Что здесь

- `programs/` — одиннадцать программ (`end: Probe`, вход `Probe\run`): девять строк и два варианта; `twins/` — те же программы без строки `end:` для LM3.
- `run_merge_held.sh` (через окно памяти) и `run_merge_held.py` — прогон каждой программы двумя дорогами: переводчик (`run_case_full.py`, ответ — код возврата программы) и LM3 (двойник, ответ — первая строка вывода).
- `build_lm3_nolimits.sh` — `tools/lm3/build.sh` при `340d114cf` без вызовов `ulimit` и `timeout` (на macOS их нет); используется для сборки раннера ядра 227.
- `ROWS-k225.tsv`, `ROWS-k227.tsv` — полные результаты (слова отказа до 400 знаков); `PROGRAMS.tsv` — заметки к программам.

## Ядра

- 225: папка `build/mac-haiku/k225-pristine` (части 677f60eed), инструмент `build/mac-haiku/tool225/lmx`, LM3 `build/mac-haiku/lm3-runner` (раннер из 340d114cf).
- 227: папка `build/texts/mc/k227v` (только чтение; копия на время прогона, удалена), инструмент `build/texts/mc/h9/lmx` (копия — `build/mac-haiku/tool227/`), LM3 `build/mac-haiku/lm3-runner-227`: экспорт, где `lmx-dev/kernel-3` = `k227v`, остальные части = 677f60eed, раннер = `tools/lm3` 340d114cf.
- Компилятор обеих сборок и прогонов: Apple clang 17.0.0 (`gcc` на этом Mac — тот же clang).
- `k227v` не совпадает с коммитом `d64414f0f`: в 10 файлах `kernel/` и в двух программах (`aim_copy_frame.lm2`, `aim_copy_graph.lm2`). Поэтому ядро 227 здесь — папка `k227v`, а не коммит.

## Таблица

Ячейка — ответ программы, либо отказ со словами. Вердикт: `green` — ответ равен ожиданию правила, `red` — ответ не равен, `refusal` — отказ.

| программа | ожидание | 225 переводчик | 225 LM3 | 227 переводчик | 227 LM3 | вердикт 225 / 227 |
|---|---|---|---|---|---|---|
| r1a_read_store_read | 55 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r1b_store_first | 7 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r2_store_combined_y | 39 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r3_method_inside | 7 | 5 | 5 | 5 | 5 | red / red |
| r4_root_calls_twice | 79 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r5_neighbour_writes | 7 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r5x_neighbour_outside | 7 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r6a_control_row4_k | 79 | 79 | 79 | 79 | 79 | green / green |
| r6b_control_row5_k | 7 | отказ: a call from outside a group whose place is needed, from a method that  | 7 | 7 | 7 | refusal / green |
| r6bx_control_outside | 7 | 5 | 5 | 5 | 5 | red / red |
| r7_two_letters | 57 | отказ: a pointer place takes a target of its Model's own layout: this one is  | отказ: a place of this TYPE is not interpreted yet: @Thread | отказ: a pointer place takes a target of its Model's own layout: this one is  | отказ: a place of this TYPE is not interpreted yet: @Thread | refusal / refusal |

## Что видно

- Строки 1, 2, 4, 5 и вариант 5x: отказ словами на обоих ядрах и обеих дорогах (на 227 слова про `merge`-путь, на 225 — «A step names no Structure»).
- Строка 3: 5 на обоих ядрах и дорогах (ожидание правила — 7; по плану mac-opus сегодня 5).
- Контроль 6a (`k`, вызов дважды): 79 на обоих ядрах и дорогах — верно.
- Контроль 6b (`k`, раскладка строки 5): на 227 — 7 на обеих дорогах. На 225 переводчик отказывает словами «a call from outside a group whose place is needed», LM3 даёт 7: на 225 дороги расходятся.
- Вариант 6bx (`k`, вызов из корня вне группы `ops`): 5 на обоих ядрах и обеих дорогах, без отказа. Запись, сделанная вызовом извне группы владельца, при чтении из корня не видна. Это расходится с ожиданием 7 и не закрыто записью владельца на 227. Вариант 5x — то же на месте `Combined\x`, но он отказывает словами по пути в слияние.
- Строка 7: отказ на обоих ядрах и обеих дорогах; записано как есть.

Раскладки строк 5 и 6b — ровно те, что mac-opus проверил (внутри группы `ops`). В предыдущем прогоне я по ошибке вынес `runNeighbour` наружу: это и дало 5 (варианты 5x и 6bx); раскладку вернул.

## Повторный прогон

Из корня репозитория: `sh dev/k3-work/mac-haiku/merge-held/run_merge_held.sh` (через `window.py run --jobs 1`). Для 227 скрипт сам копирует `k227v` и удаляет копию после прогона; инструмент 227 берётся из `build/mac-haiku/tool227/lmx`.
