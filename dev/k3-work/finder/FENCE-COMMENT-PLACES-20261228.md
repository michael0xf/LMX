# FENCE-COMMENT-PLACES-20261228 (finder, для haiku; только поиск, без правок)

Вопрос: где решается «комментарий или заборная строка» по знаку `*` или `#`. Файлы и строки — по состоянию main на 28 декабря 2026.

## (1) Писатель, который пишет исходник обратно (печать)

- `lmx-dev/kernel-3/kernel/printer.lm2:149` — `state_place_column:` (метод, в котором пишется забор).
- `printer.lm2:172` — `Printer\state_char_count\repeat(state '*' stars)` — забор пишется количеством звёздочек `stars`, длина забора берётся из вычисления (см. п. 2 ниже).
- `printer.lm2:178–180` — внутри текста: звёздочка, стоящая у начала строки или после пробела/таба/перевода строки, считается словом звёздочек; её длина `run` сравнивается с забором, длиннее забора — пишется на одну звёздочку больше (комментарий `printer.lm2:10–11`: «a word of asterisks longer than the fence is written with one more, which reading takes away again (2.7: «A word of M asterisks, where M > N…»)»).
- `printer.lm2:191` — второй вызов `repeat(state '*' stars)` (закрывающий забор).
- `printer.lm2:198` — `bytes_count_stars:` — вычисляет, есть ли в тексте строка из одних звёздочек и пробелов, которая закрыла бы забор такой длины (комментарий `printer.lm2:198–…`).
- `printer.lm2:207` — `while: i < count && bytes[i] = '*'` — счёт звёздочек в `bytes_count_stars`.
- `printer.lm2:1033` — `if: i < count && bytes[i] = '#'` — метод `arena_name` (`printer.lm2:1023`), решает, что `#` в имени.

Вывод по вопросу (1): забор пишется НЕ по переводу строки и НЕ по виду строки из `#`: длина выбирается так, чтобы не совпасть ни с одной строкой текста из звёздочек (`bytes_count_stars`). Писатель пишет звёздочки (`*`), не `###`; решётки в забор не пишутся. Это расходится с вашим ожиданием «должен писать ###».

## (2) Обходы дерева и `length`

- Файлы, где есть слово «comment» (обход/печать): `builder.lm2, calls.lm2, catalogue.lm2, door.lm2, graph.lm2, interpreter.lm2, interpreter_post.lm2, l1_graph.lm2, layout.lm2, literal.lm2, modifiers.lm2, native_rows.lm2` (список неполный, grep по слову).
- `literal.lm2:549–597` — `sign_fence:` / `fence :size_t` — распознавание забора (`'"'`, `'\''`, `'='`) с длиной 3–80. Забор `*` в этом месте не распознаётся (знаки `"`, `'`, `=`).
- `reader.lm2:457–459` — `fence_line:` → `Scan\text_start_end_index_count_to_int\match_block_string_fence_line` (блочный текст `=`); `reader.lm2:238` — `fenced` в ограничении уровня.
- Ядро: строки `# …` в коде читателя (`reader.lm2:229`, «a raw comment ends at its closing fence») — `raw comment` ведётся через `match_raw_comment_fence_line` (`reader.lm2:460`).
- Виды строк в читателе: `Reader\shape\comment` — проверено Haiku: потребляет только reader.lm2 (не проверял повторно).

## (3) MCP-проверщик и его путь в tools/lmx_dev

- `tools/lmx_dev/native_syntax.py` — docstring модуля (первые строки): «answers a line `### <number> <code>` (0 accepted, 2 refused …, 1 cannot be checked). The LMX fences of Markdown documents go through the same checker»; ответы — формат строки `### N code` из самого проверщика, не забор исходника.
- `native_syntax.py:318–326` — `check_many…`: «`files` … were written by the caller (the fences of a page, doc_examples.py)».
- Проверщик — `lmx-dev/kernel-3/tests/syntax_check.lm2` (`SyntaxCheck\run`), по тексту модуля.
- Пути запуска: `tools/lmx_dev/syntax_build_wsl.sh`, `syntax_many_wsl.sh`, `natives_by_tool_wsl.sh`.

## (4) Подсветка сайта и Commander

- Сайт: по модулю native_syntax: «The JavaScript parser of lmx-dev/js-parser is the site's highlighter» — файлов js-parser в этом поиске не открывал (`lmx-dev/js-parser`).
- Grep по «raw comment» / «fence» в docs/com.mtk.map и docs/core_catalog/reading, *.js/*.json: найдено `docs/core_catalog/reading/content_b.json` (только имя совпало, содержимое не разбирал).
- Цвета Commander: в поиске не найдено (не искал отдельно по dev/).

Что не делалось: правок, прогонов, проверок грамматики.
