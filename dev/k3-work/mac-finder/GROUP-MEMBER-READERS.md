# Места, которые читают члены объявляющего блока сами (`int: a := 1, b`), kernel-3

Запрос examples (по поручению opus): каждое место в `lmx-dev/kernel-3/kernel/` на main (снимок `6de49b188`; в запросе — `a9206fd91`, он уже позади), которое читает члены блока само: спрашивает ячейку, атом она или `:=`-Frame, или берёт `operation cells + 1` как значение. Не записаны места, которые только спрашивают, является ли Frame блоком. Коммита нет.

## Метод

- Полный скан (строки с `field\atom`, `field\frame`, `:=` в Frame, `cells + 1U`, `cells[1]`, `cells[2]`, `+ 1U) )`): 467 совпадений в 25 файлах. Полный список с методом — `dev/k3-work/mac-finder/GROUP-MEMBER-HITS.txt`.
- Здесь — отобранные места, где ячейка члена трогается как имя или как значение. Места, где трогаются только списки (`l1_headers`, `l1_state`: `cells[0]`, `cells[1]`, `cells[2]` внутри списков, а не блока), отмечены как «список» и не считаются.
- Полнота не гарантирована: методы `walk.lm2 state_owner_leaf_text_to_int` (10 совпадений), `state_holder_text_to_int` (12), `state_step_out_to_int` (10), `state_unset_to_int` (14) разобраны по строкам только частично.

## Места (что берёт: имя, значение, или оба)

| файл:строка | метод | что спрашивает / берёт | имя / значение |
|---|---|---|---|
| walk.lm2:10452, 10456 | `state_slot_text_to_int` | `field = Printer\field\atom`, `field = Printer\field\frame` для ячейки слота | спрашивает ячейку (атом или Frame) |
| walk.lm2:10651 | `state_slot_text_to_int` | `cells + 1U` передаётся в `node` | значение (первый член) |
| walk.lm2:10731 | `state_slot_text_to_int` | `door_cell` Frame длины 1 и имя | имя + ячейка |
| walk.lm2:10760 | `state_slot_text_to_int` | `bare` и атом у `wrapped` | имя (атом) |
| walk.lm2:10831 | `state_slot_text_to_int` | `probe_cells + probe_at` — Frame и имя `:=`-пары | имя и ячейка |
| walk.lm2:10954–10956 | `state_slot_text_to_int` | `actuals + k` — Frame с `:=`; `pair` длины 2, `pair[0]` атом | имя (атом) + значение (`pair[1]`) |
| walk.lm2:1925, 2282, 2284, 7795 | `state_reads_to_int`, `state_unset_to_int`, `state_slot_out_to_int` | `cells + 1U` как значение | значение |
| walk.lm2:5688–5691 | (метод у строки 5688) | `first_cell` атом и `step_cells + 1U` атом | имя (первый) и значение (следующий) |
| walk.lm2:10260–10265 | (метод у строки 10260) | `first_cell` атом и `path_cells + 1U` атом, `described := path_cells + 1U` | имя и значение |
| interpreter.lm2:1097, 1101, 1103, 1106, 1137 | `state_slot_to_int` | `Printer\arena_place\field(arena slot)` атом/Frame и слово `return`, `throws`, `throw`, `@` | имя (слово) + ячейка |
| interpreter.lm2:1242, 1421, 1715 | `state_slot_to_int` | `cells + 1U` в `state_slot_to_int\computed` | значение (первый член) |
| interpreter.lm2:1706 | `state_slot_to_int` (arrayed) | `cells + 1U` в `arrayed` | значение |
| interpreter.lm2:1288 | `state_slot_to_int` | `steps + length(holder) - 1U` — Frame | ячейка (последний член) |
| interpreter.lm2:1789, 1804 | `state_slot_to_int` | `cells[1]` как Structure | значение |
| interpreter.lm2:1045 | `state_slot_to_int` | `field != square && field != frame` | ячейка (вид) |
| unit.lm2:1384–1386 | `state_slot_to_int` | `field = frame`, имя модификатора, `member(state slot)` | имя + ячейка |
| fold.lm2:138, 149 | `list_values_slot_operand_to_int` | `cells + 1U` как `list`; `cells + 1U second` | значение (первый) и `second` |
| fold.lm2:175–179 | (метод у строки 175) | `picked := cells + 1`, `rest := cells + 2` | значение и остаток |
| builder.lm2:1301–1312 | (метод у строки 1301) | `cells[1]` как имя (`written`, `marked`), `held[0] := cells[1]` | имя |
| builder.lm2:200, 204 | (метод у строки 200) | `cells + 1U` (`pointed`), `cells + 2U` (`lookup`) | значение и имя |
| builder.lm2:625 | (метод у строки 625) | `cells + 1U` в `marked` | значение |
| builder.lm2:233 | (метод у строки 233) | `cells[2]` в `type_literal_negate` | значение |
| writer.lm2:300–312, 436, 664 | `state` / `state_form_at_to_ref_char` | `colon_headed(cells + at - 1)` (имя перед членом) и роль `declaration` | имя |
| writer.lm2 `arena_slot_to_int\colon_headed` | `arena_slot_to_int` | ячейка с двоеточием | имя |
| unit_declarations.lm2:411, 424, 443 | `arena_slot_to_int` | `is_data(cells + at)` | ячейка (член DATA) |
| graph.lm2:92 | `cell_asked` | `arena_place_named_declared_to_ref_lmx\head_known` | имя |
| builder.lm2 `arena_place_named_declared_to_ref_lmx` (1122) | — | головa по имени | имя |

## Списки (не члены блока; не считаются)

- `l1_headers.lm2:220–221, 287, 378–379` — `cells[1]`, `cells[2]` в списке `heads`.
- `l1_state.lm2:154, 169, 241–242` — `cells[0]`, `cells[1]`, `cells[2]` в списке.
- `reader.lm2:3383` — `cells := cells + 1U` в разборе текста.

## Что из этого следует для запроса opus (короткая сводка)

- Самые частые читатели члена — `walk.lm2 state_slot_text_to_int` (33 совпадения) и `interpreter.lm2 state_slot_to_int` (24): оба берут либо первый член как значение (`cells + 1U`), либо атом как имя (`:=`-пара).
- Имя члена берётся как `cells[1]` в `builder.lm2` и как `pair[0]` в `walk.lm2:10956`; значение — `cells + 1U` или `pair[1]`. Общего метода, который отдаёт имя и значение члена, в списке нет: каждое место сам разбирает пару.
- Метода «члены блока», который бы разбирал `int: a := 1, b` в одном месте, нет; поэтому одно место на тип формы может расходиться с другим.

## Что не проверено

- Полный разбор методов с 10–14 совпадениями (`state_owner_leaf_text_to_int`, `state_holder_text_to_int`, `state_step_out_to_int`, `state_unset_to_int`).
- Тесты: не искал, где проверяется чтение члена блока.
