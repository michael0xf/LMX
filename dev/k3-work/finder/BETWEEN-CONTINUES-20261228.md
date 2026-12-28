# BETWEEN-CONTINUES-20261228 (finder, для fable_pc; только чтение; дерево main lmx-dev/kernel-3/kernel)

Для каждого вызова `Builder\arena_root_bytes_count_refusal\continued`: что читает ГРАФ между ним и следующим приписыванием к тому же корню (по строкам до следующего вызова continued или до 25 строк). «Читает граф» — обход ячеек `cells[...]`, `Records\value\type_of`, `Names\…`, `NativeRows\…`, `Types\…`, `Printer\…`, `Tool\…path`, `Platform\text_count\line` над узлом. Итог по окну — номера строк.

| место | что между ним и следующим приписыванием (файл:строка) | что читает граф |
|---|---|---|
| tool.lm2:565 → 569 | `if: …continued(…) != 0 || length(root) != old + …` → `return: 3` → `LowerOut\text_to_int\release(head)` → `cells :@@ (cast: (@@) root\storage)` → `frame … cells[old]` (569) | да, один чтение ячейки `cells[old]` — кадр, а не обход |
| tool.lm2:571 | `code :int …continued(arena frame bytes size …)` → `Memory\address\free(bytes)` → `if: code = 2` → `Platform\path_line_text_detail\report(…)` → `Document\document\close(refusal)` → `settled_out@ := …` → `LowerOut\text_to_int\release(path)` (571–584) | нет обхода графа (только текст отказа и освобождение) |
| tool.lm2:850 → 854 | то же, что 565: `…continued(…) != 0 || length(root) != old + …` → `return: 3` → `LowerOut\text_to_int\release(line)` → `cells[old]` (854) | да, чтение `cells[old]` |
| tool.lm2:856 | то же, что 571: отказ и освобождение, без обхода | нет |
| tool.lm2:1446 → 1449 | `…continued(…) != 0 || length(root)…` → `return: 3` → `cells :@@ (cast: (@@) root\storage)` → `frame … cells[old]` (1449) | да, `cells[old]` |
| tool.lm2:1454 | `code :int …continued(arena frame texts[k] sizes[k] @refusal @part)` (в цикле) — между вызовами цикл по `texts`/`sizes` (не граф) | нет |
| tool.lm2:1467 → 1483 | `…continued(arena frame face_text…) != 0` → `return: 3` → `settled_out@ := …` → `return: 0` → группа `arena_errors:` `report:` (1483): `Records\value\type_of((cast: (@byte) diagnostic\node))` (1490) и `Tool\arena_node_text_to_int\path(arena diagnostic\node place)` | да, после приписывания — обход узлов ошибок (`diagnostic\node`, тип записи, путь) |
| tool.lm2:1627 | `if: whole\used != started && …continued(arena root whole\bytes + started …)` — ближайших чтений графа в окне до 25 строк не найдено | нет (по окну) |
| tool.lm2:1684 | `answered :int …continued(arena root own\bytes own\used @refusal @settled)` — далее в окне чтений графа не найдено | нет (по окну) |
| catalogue.lm2:186 | `went :int …continued(arena (cast: (@KernelLmx) cells[0]) text count @refused …)` — далее в окне чтений графа не найдено; `cells[0]` — берётся до вызова | только `cells[0]` до вызова |
| stub.lm2:323 | `if: Builder\arena_root_bytes_count_refusal\continued(arena root text + split count - split @refusal @settled) != 0` → `root := 0` → `else: root := L1Graph\arena_bytes_count_refusal\read(arena text count @refusal)` (стр. ~326). Перед вызовом (296–322): `L1Graph` read и `Names\arena_to_ref_name_index\addresses/spellings` (296–297), `NativeRows`-подобного чтения нет, `child\parent` / `cells[at]` обход корня (313–318 — `cells[at]`, `Records\value\type_of`, `child\parent`) | да, ДО вызова: обход ячеек корня и смена родителя; ПОСЛЕ — ничего до следующего приписывания |

## Итог (для fable_pc)
- Между приписываниями граф читают: tool.lm2:565, 850, 1446 (чтение `cells[old]` — кадр, не обход); tool.lm2:1467 (обход `diagnostic\node`, `Tool\arena_node_text_to_int\path`).
- Не читают граф в окне: tool.lm2:571, 856, 1454, 1627, 1684; catalogue.lm2:186; stub.lm2:323 (обход корня — до вызова, не между).
- Не разбирал: что делает `Tool\arena_node_text_to_int\path` (вызывает ли NativeRows/Names — не проверено); вызовы за пределами окна 25 строк.
