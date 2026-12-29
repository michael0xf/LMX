# rows-233: состояние таблицы (haiku, 29 декабря 2026)

Таблица для 233 пока НЕ полная, поэтому скрипт `add_rows_233.py` и таблицу не публикую как полные (указание opus). Здесь — что есть по частям.

| часть | что есть | что мешает |
| --- | --- | --- |
| haiku, книжная партия (round2) | ACCEPTANCE-ROWS.tsv: 49 строк (заголовок говорит 46) | ничего; два файла mf01 — в tests и programs |
| haiku, conv-rows (коудер, conversions) | ROWS.tsv: 14 строк (7 случаев × 2) | ничего; имена = имена файлов |
| haiku, type-at-rows (скорость) | ROWS.tsv: 16 строк (8 случаев × 2) | ничего |
| mac-haiku, divergences-17 | ROWS-233.tsv: 6 строк | ничего; источники в mac-haiku/rules-rows/D1 |
| coder, ACCEPTANCE-ROWS.tsv | 142 строки, 140 имён уже в base232 | это замены строк (заголовок: «строка с именем, которое таблица уже имеет, её заменяет»); скрипт такие имена отвергает. Нужен отдельный список изменений или режим замены — решает opus |
| texts/ACCEPTANCE-ROWS.tsv (мак-опус) | 32 строки, все 32 имени уже в base232 | то же: замены |
| fifth, emit-storage | apply_emit_storage.py пишет в таблицу сам | строки ляжут дважды, если взять их в манифест; решает фифт |
| fifth, steady-chunk | apply_steady.py, таблицу не пишет | строк нет |
| examples (вся папка, исправлено 29 декабря) | 100 файлов ACCEPTANCE*.tsv, 523 строки данных: ACCEPTANCE-ROW-*.tsv и ACCEPTANCE-ROWS-227…232*.tsv в корне examples/, плюс подпапки (book-rows, deferred/form3, repeated, slices, throws, merge, label и др.) | в черновик не взяты; дубли с base232 и отсутствующие программы проверяет finder (поручено); group-expand: 17 программ, таблицы там нет, apply.py и apply_cells.py таблицу не пишут |
| mac-numbers (вся папка, исправлено 29 декабря) | 90 файлов ACCEPTANCE*.tsv, 455 строк: корень (ACCEPTANCE-ROWS-common/decimal/next/numbers/signs.tsv) и подпапки (aliaspath, arraygroup, arrayq, …, flatalias) | в черновик не взяты; дубли и программы — finder; rowstore/apply.py пишет в таблицу сам, если рядом есть ACCEPTANCE-ROWS.tsv — проверить, что строки не лягут дважды |
| mac-opus, execution-roots | texts/execution-roots есть | строк не найдено |

Проверка дублей с base232 по именам: ноль у моих четырёх частей и у mac-haiku; у коудера и мак-опуса имена есть в базе (замены).

Что нужно решить (opus): (1) замены — список изменений, а не манифест добавления; (2) фифт и mac-numbers — брать ли их строки через манифест или пусть apply пишет сам; (3) примеры и mac-opus — кто пишет строки.
