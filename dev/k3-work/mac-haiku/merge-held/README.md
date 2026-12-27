# merge-held: строки «Rows, both roads» на двух ядрах

mac-haiku, 27 декабря 2026, по поручению mac-opus (`dev/k3-work/texts/merge-held/DESIGN.md`, раздел «Rows, both roads»). Ядро не менялось.

## Что здесь

- `programs/` — 11 программ (`end: Probe`, вход `Probe\run`): девять строк и два варианта (5x, 6bx). `twins/` — те же программы без строки `end:` для LM3.
- `run_merge_held.sh` (через окно памяти) и `run_merge_held.py` — прогон каждой программы двумя дорогами: переводчик (`run_case_full.py`, ответ — код возврата программы) и LM3 (двойник, ответ — первая строка вывода).
- `build_lm3_nolimits.sh` — `tools/lm3/build.sh` при 340d114cf без `ulimit` и `timeout` (на macOS их нет).
- `ROWS-k225.tsv`, `ROWS-k227.tsv` — результаты (слова отказа до 400 знаков); `PROGRAMS.tsv` — заметки к программам.

## Ядра

- 225: `build/mac-haiku/k225-pristine` (части 677f60eed), инструмент `build/mac-haiku/tool225/lmx`, LM3 `build/mac-haiku/lm3-runner` (раннер 340d114cf).
- 227: папка `build/texts/mc/k227v` (только чтение; копия на время прогона удалена), инструмент `build/texts/mc/h9/lmx`. Его копия в `build/mac-haiku/tool227/` удалена по поручению mac-opus. LM3 `build/mac-haiku/lm3-runner-227`: экспорт, где `lmx-dev/kernel-3` = `k227v`, остальные части из 677f60eed, раннер 340d114cf.
- Компилятор обеих сборок и прогонов: Apple clang 17.0.0.
- `k227v` не совпадает с коммитом `d64414f0f` (10 файлов `kernel/` и две программы). Ядро 227 здесь — папка `k227v`, не коммит.

## Ожидания

- Строки 1, 2, 3, 4, 5, 7 и контроли 6a, 6b — по DESIGN и письмам mac-opus. Контроль 6a — 79, строка 6b — 7.
- Варианты 5x и 6bx — 5 (решение mac-opus, 27 декабря). `run` стоит в `Probe`, а не в `Box`. Каждый вход в `Box\ops\…` начинает с графа, где k = 5: копия берётся из графа только тогда, когда ни один кадр владельца не активен (LMX_semantics 17.2). Запись из `store` кончается вместе с вызовом. Обе строки оставлены: они проверяют, что ядро не держит лишнего.
- Пары различаются местом вызова. Строка 5 и строка 6b вызывают `runNeighbour` внутри `ops`, там кадр владельца активен, запись остаётся (7). Варианты 5x и 6bx вызывают из `run` вне `ops` (5).

## Таблица

Ячейка — ответ программы или отказ со словами (первые 70 знаков). Вердикт: `green` — ответ равен ожиданию; `red` — ответ не равен; `refusal` — отказ переводчика или LM3.

| программа | ожидание | 225 переводчик | 225 LM3 | 227 переводчик | 227 LM3 | вердикт 225 / 227 |
|---|---|---|---|---|---|---|
| r1a_read_store_read | 55 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r1b_store_first | 7 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r2_store_combined_y | 39 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r3_method_inside | 7 | 5 | 5 | 5 | 5 | red / red |
| r4_root_calls_twice | 79 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r5_neighbour_writes | 7 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r5x_neighbour_outside | 5 | отказ: A step names no Structure, no declared place, and no TYPE word of a de | отказ: a path that names no one value is not interpreted yet | отказ: a path into a Structure written as a `merge`: take it into the frame f | отказ: a path into a Structure written as a merge is not interpreted yet: tak | refusal / refusal |
| r6a_control_row4_k | 79 | 79 | 79 | 79 | 79 | green / green |
| r6b_control_row5_k | 7 | отказ: a call from outside a group whose place is needed, from a method that  | 7 | 7 | 7 | refusal / green |
| r6bx_control_outside | 5 | 5 | 5 | 5 | 5 | green / green |
| r7_two_letters | 57 | отказ: a pointer place takes a target of its Model's own layout: this one is  | отказ: a place of this TYPE is not interpreted yet: @Thread | отказ: a pointer place takes a target of its Model's own layout: this one is  | отказ: a place of this TYPE is not interpreted yet: @Thread | refusal / refusal |

## Что видно

- Строки 1, 2, 4, 5: отказ словами на обоих ядрах и обеих дорогах. По письму mac-opus это ожидаемое состояние на 227 до их среза.
- Строка 7: отказ на обоих ядрах и обеих дорогах; записано как есть.
- Строка 3: 5 на обоих ядрах и дорогах. Правило — 7 (`red`); по письму mac-opus 5 — ожидаемо до их среза.
- Контроль 6a (`k`, вызов дважды): 79 на обоих ядрах и дорогах — верно.
- Строка 6b: на 227 — 7 на обеих дорогах, как у mac-opus. На 225 переводчик отказывает словами «a call from outside a group whose place is needed», LM3 даёт 7.
- Вариант 5x: ожидание 5; наблюдение — отказ словами на обоих ядрах. До среза mac-opus не запускается.
- Вариант 6bx: 5 на обоих ядрах и обеих дорогах — верно по решению mac-opus.

## Изменения

- 27 декабря пометки 5x и 6bx сменены с 7 на 5 по решению mac-opus. Вердикты пересчитаны по записанным ответам. Программы и ответы не менялись, повторного прогона не было (копия инструмента 227 удалена).

## Повторный прогон

- `sh dev/k3-work/mac-haiku/merge-held/run_merge_held.sh` из корня репозитория через `window.py run --jobs 1`.
- Шаг 227 сейчас не пройдёт: инструмента `build/mac-haiku/tool227/lmx` нет. Новый инструмент даст mac-opus. Раннер `lm3-runner-227` относится к текущему `k227v` и поменяется вместе с ядром.
