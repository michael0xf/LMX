# Места walk.lm2, где читаются объявления из блока с TYPE-головой (`int: a := 1, b := 2`, `size_t: a b`)

Запрос coder (INT-BLOCK, срез «`int: a := 1, b := 2` → один плотный `[n]T`»). Только чтение. Номера — `lmx-dev/kernel-3/kernel/walk.lm2` на `main` 52786cdec. Колонки: место — группа\метод — что берёт (имя / значение / TYPE). Проверка по `":="` и обход без неё — в одной таблице, отмечено в колонке «кто».

## A. Проверка `":="` (признак «имя := значение»)

| Строка | Группа\метод | Кто | Что берёт |
| --- | --- | --- | --- |
| 2517 | `state_reads_to_int\cell` | := | имя (`cells + 1U`) из `held` длины 2: значение — ячейка `cells+1`, имя — метка `:=`-пары |
| 2589 | `state_method_reads_to_int\method` | := | то же для метода: `label := …` с `length(held) = 2U`, без составного имени |
| 2923, 2925 | `state_unset_to_int\cell` | := | `length(holder) = 2U`: `:=` с актуалом (2923) или без (2925); значение `(cells + 1U)` |
| 5634 | `state_slot_indent_text_to_int\array_block` | := (через `pair_cell`) | ячейка-пара; печатает блок-массив |
| 6052, 6058, 6065, 6110 | `state_slot_indent_text_to_int\statement_once` | := | `name := …` с `length(body) = 2U`: значение — `body[1]`, имя — `body[0]`, TYPE — голова блока |
| 6088, 6101 | там же | := | то же, с ветками на `Printer\field\atom` и вложенный блок |
| 6188 | `block_declares` | := | голова блока `head := ":="` → блок одного члена: `@: callback := v` (отдельный случай) |
| 9063, 9085 | `state_slot_out_to_int\infix` | := | оператор присваивания: 9085 — `kind = assignment` и не `:=` (отказ) |
| 11363 | `state_slot_group_to_int\labelled` | := | `sign` = `:=` для именованного входа группы |
| 13199 | `state_slot_text_to_int\infix` | := | флаг `assigning` |
| 14682 | `state_name_given_indent_text_to_int\stored` | := | ячейка с меткой `:=` внутри блока, пишется имя + значение |
| 14832 | `state_root_slot_unsure_indent_text_to_int\statement_calls` | := | `name := …` с `length(holder) = 2U` в корне |
| 15343 | `state_slot_serial_answer_indent_text_to_int\row` | := (через `valued`) | ячейка с меткой `:=`, пишется как значение строки |

## B. Обход блока без `:=` (ячейки блока перебираются)

| Строка | Группа\метод | Что берёт |
| --- | --- | --- |
| 2820–3058 | `state_unset_to_int\cell` и ветки `else` (2860–3058) | ячейки блока по порядку: имя (`Names\arena_slot\lookup`), TYPE (голова), значение — `cells + 1` или «неинициализирован» (`given(state cells count 0)`, 2929, 2932, 2975, 3058) |
| 2971 | `state_unset_to_int\cell` (ветка `else`) | `declares_fields` и `state\named = 1`: поля блока-объявления; кто — `declared_here = holder` |
| 2969 | там же | `field_at` — перебор полей; тип поля `Printer\field\record` / `declaration` |
| 5000 | `state_slot_limit_into_to_int\headed` | блок с TYPE-головой без двери: `state_block_to_int\assigned` = 0 → обычный блок |
| 5118 | `state_slot_indent_text_to_int\cells` | `unset_answer` по ячейкам блока (`inner + at`) |
| 6143 | `state_slot_indent_text_to_int\statement_once` | дверь (`CDoor`) + `state_block_to_int\assigned`: блок `c.T: m := value` объявляет имена |
| 6156 | `statement_once` | `declares :int block_declares()` — признак «объявляет» |
| 6171–6200 | `block_declares` | поднимается по уровням (`length(block) = 1U`), берёт голову (`Names\arena_slot\lookup`), тип через `state_view_to_ref_lmx\classify`, проверка `state_door_to_ref_lmx\layout` и `state_block_to_int\assigned`; затем перебирает `members` (6200+): имена и значения блока |
| 9354 | `state_frame_to_int\declaring` | кадр: перебор `cells`, имя (`Names\arena_slot\lookup`), признак `Printer\field\frame` и `return` |
| 10627 | `state_block_to_int\assigned` | каждая ячейка блока — `Printer\field\frame` и имя; берёт имя (`Names\arena_slot\lookup`) и возвращает 1, только если все ячейки — `name := value` (или голые имена у двери с `CDoor`) |
| 12162, 12285, 13331 | `state_slot_text_to_int\framed`, `\through_call`; `state_slot_binding_text_to_int\bind_write` | ячейки кадра в актуалах: имя и значение; 13331 — `bind_write` для связывания |
| 13782 | `state_owner_leaf_text_to_int\graph_place` | лист кадра: имя через `Names\arena_slot\lookup(arena leaf)` |

## C. Умолчания входов и формалы (чтение ячеек блока как входов)

| Строка | Группа\метод | Что берёт |
| --- | --- | --- |
| 13555–13566 | `state_slot_binding_text_to_int\bind_write` (ветка `else`) | формал: `state_formal_to_ref_lmx\declared` → TYPE; массив, если TYPE — массив; `graph_part` из `state_slot_text_to_int\graph_input`; вычисленное значение — `state_default_to_ref\value(state formal_cell)` (13563): вход с умолчанием из ячейки блока; предел 63 (`at > 63U`) |
| 11159–11173 | `state_slot_group_to_int` (именованный актуал) | `name := value`: значение — актуал, имя — метка; берётся по входу группы |
| 11356 | `state_slot_group_to_int` (`whether the actual at slot is a named one`) | проверка, что имя — вход группы, по `:=` |

## D. Пути и `state_block_to_*`

- Единственная функция `state_block_to_*` в walk.lm2 — `state_block_to_int` (`walk.lm2:10613–10640`, метод `assigned`). Её вызывают: `state_slot_limit_into_to_int\headed` (5000), `statement_once` (6143), `block_declares` (6195). Ветки `state_block_to_ref_lmx` в walk.lm2 нет; она есть в `interpreter.lm2:2383–2386` (см. `ITERATE-GROUND.md`).
- Путь (`Walk\state_path…`, «path» в тексте): по поиску в walk.lm2 пути блока с TYPE-головой не выделил отдельно; `block_declares` и `state_block_to_int\assigned` — основные.

## Что не прослежено

- Как `framed` и `through_call` (12162, 12285) разбирают имя и значение внутри блока по шагам; нужен отдельный проход.
- Точные строки для ветки `int:` (встроенный TYPE) против `c.T:` (дверь): ветвление в `block_declares` (6195) и `assigned` (10627) проверено по тексту, но не по прогону.
- Отдельных вызовов «имя + значение → массив `[n]T`» в walk.lm2 нет: это в builder (см. `builder.lm2:431`, `Arrays\arena_description_parent_count_source\create`, по ответу coder).

## E. Видит ли место блок DATA (прямо под Structure или в корне, не в теле метода) — дописано по запросу coder

Что известно о самих признаках (по коду, номера на 52786cdec):
- `state\method` ставится в одном месте — `walk.lm2:7771` (`state\method := method`, для скрытых мест при вызове без активного владельца). Чтения: 66, 284–304, 849, 853, 2607, 2963, 2970, 3683, 5094.
- Единственная проверка «корневой код» в обходе операторов: `walk.lm2:2963` — `declares_fields = (state\r0 != 0 && state\method = state\code_root)`. Для блока-объявления: в корне кода имя объявляет само себя; в методе — поля (2963–2971).
- `walk.lm2:2970` — `declared_here = Walk\state_holder_name_to_ref_lmx\level(state state\method label)`: уровень, на котором имя объявлено, ищется от `state\method`.
- Проверки «внутри тела метода» по `state\method` в остальных местах таблицы A–C я не нашёл; кто вызывает функции обхода для DATA, по этим строкам не видно.

| Место | Да / нет | По чему видно |
| --- | --- | --- |
| 2517 `state_reads_to_int\cell` | не проверено | в функции нет `state\method`; видимость задаёт вызывающий `state_reads_to_int` (не прослежено) |
| 2589 `state_method_reads_to_int\method` | не проверено | имя функции — «для метода»; ветки DATA в самой функции не выделены |
| 2923, 2925 `state_unset_to_int\cell` | не проверено | в этих ветках нет проверки метода |
| 2971 (ветка `else`, `declares_fields`) | **да** для блока в корне кода (проверка 2963); для блока под Structure не в корне — **не подтверждено** (2970 только находит уровень имени от `state\method`) | `state\r0 != 0 && state\method = state\code_root` (2963); `declared_here = holder` (2970) |
| 5000 `state_slot_limit_into_to_int\headed` | не проверено | вызывается из 298 и 4210 — кто из них даёт DATA, не прослежено |
| 5634 `array_block` | не проверено | в строке нет признака уровня |
| 6052–6110 `statement_once` | **вероятно нет**, не подтверждено — по имени это обход операторов тела (CODE); проверки `state\method` в самой функции не найдено | цепочка `state_slot_indent_text_to_int`; вызывающие не прослежены |
| 6143 `statement_once` (дверь `CDoor`) | не проверено | та же функция, что 6052–6110 |
| 6156, 6171–6200 `block_declares` | не проверено | поднимается по уровням (`length(block) = 1U`) от `above`, но признака «метод» нет; блок под Structure проходит, если его голова — тип |
| 6188 (`@: callback := v`) | не проверено | одиночный блок `@`, в DATA не выделен |
| 9063, 9085 `infix` | нет | функция разбирает выражения (CODE) |
| 9354 `state_frame_to_int\declaring` | не проверено | нет проверки метода; обходит кадр, в котором стоит блок |
| 10627 `state_block_to_int\assigned` | не проверено | нет проверки метода; видит любой блок с TYPE-головой из `CDoor`/`layout`, DATA или CODE |
| 11159–11173, 11356 `state_slot_group_to_int` | **да** для входов группы по тексту комментария (именованный актуал — вход группы, не тело) — прогоном не проверено | проверка «имя — вход группы» (11356) |
| 12162 `framed`, 12285 `through_call`, 13331 `bind_write` | не проверено | в строках нет `state\method` |
| 13555–13566 `bind_write` → `state_default_to_ref\value` (2355) | **да** для формалов группы (умолчания входов) | формал берётся через `state_formal_to_ref_lmx\declared` (в `bind_write`, строки перед 13563) и `state_default_to_ref\value(state formal_cell)` (13563); `state_default_to_ref` отказывает только для массива (2358–2360) |
| 13782 `graph_place` | не проверено | лист кадра, без проверки метода |
| 14682 `stored`, 14832 `statement_calls`, 15343 `row` | не проверено | нет признака уровня в строке |

Сторона unit.lm2 и unit_declarations.lm2:
- **Печать DATA-блока в граф программы.** `unit.lm2:1305–1320` (`data:`): `printed = state_holder_to_ref_lmx\printed(holder)`; при выбранном unit (`state\unit != 0`) блок печатается только если `Unit\key_to_int\selected(...)` и `Unit\state_holder_to_int\has_method(state holder)` (1307–1309), то есть блок с методами. При `state\unit = 0` — без этого отбора. Печать DATA как L1-текста — `unit_text.lm2` (шапка: «The data writer of a unit: the DATA of a module as L1 text, block by block», `unit_text.lm2:3`).
- **`state\flat`** — `unit.lm2:1372–1375`: `Unit\state_holder_key_to_int\data(state holder key)` при плоской печати.
- **Умолчания входов в unit.lm2 и unit_declarations.lm2 — нет.** Слово `default` в unit_declarations.lm2 (233, 270, 291, 385) и unit.lm2 (687–690) — имя os-ветки (`default` для `os:`), а не значение входа. Умолчания входов вычисляет walk (`state_default_to_ref`, `walk.lm2:2355`; вызов 13563).
- **unit_declarations.lm2:** только записи `layout`/`tls` (шапка, строки 1–5) и разделение «группа или реестр» по `arena_holder_to_int\holds_methods` (`unit_declarations.lm2:340`): реестр — только записи; группа с методами — не реестр. Блоки с умолчаниями входов здесь не разбираются.

Не проверено: вызывающие `state_slot_limit_into_to_int` (298, 4210) и `statement_once`; где и как `state\code_root` ставится (в коде присваиваний не найдено, вероятно, при создании состояния). Для строк «не проверено» нужен проход по вызывающим или прогон.
