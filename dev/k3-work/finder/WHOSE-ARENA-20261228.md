# WHOSE-ARENA-20261228 (finder, для fable_pc; только поиск; таблица WHOSE-ARENA-20261228.tsv)

Выводов нет, только места. Числа по службам (по grep; часть мест не разобрана по методам — это отмечено в таблице).

| служба | открытие новой арены (Message…open) | создатели с ареной состояния / арены вызывающего (grep) |
|---|---|---|
| транслятор Walk/Unit (walk.lm2, unit.lm2) | 0 в walk.lm2 и unit.lm2 | state\arena: intern 8; arena: intern 150, create 12 (walk.lm2); state\arena: intern 2, create 2 (unit.lm2) |
| интерпретатор (interpreter.lm2) | 4 (12389, 12471, 12640; 1205 — арена Thread-а, не open) | state\arena: intern 10, create 1; arena: intern 52, create 19 |
| печать текста (printer.lm2, writer.lm2, sys.lm2:188) | printer: 0; writer: не найдено | writer: arena intern 1, create 2; sys.toLmx: arena (параметр) |
| копировщик (graph_transfer.lm2) | 3 (1193, 1230, 1256; арена источника) | scratch (1197 create) |
| tool.lm2 (читает и переводит) | 3 (127, 332 — own; 2079–2081 — above/side/donor) | текст рецепта: arena=own (1834) |
| stub.lm2 (загрузка) | 2 (374, 377) | create(arena: 7; не разобраны) |
| parser_service.lm2 | 3 (41, 91, 245) | create(arena: 1 |

Что искал и не нашёл: открытие арены в printer.lm2 и в walk.lm2/unit.lm2 (по Message…open); прямой вызов `Builder\…\open` с новой ареной (builder levels — только C-куча, builder.lm2:1669).

Не разобрано построчно: все intern(arena / create(arena в walk, interpreter, stub; имена методов для строк 742, 1230, 1256, 91, 245, 2079–2081, 12389, 12471, 12640; класс tool.lm2 у translate (1812–).
