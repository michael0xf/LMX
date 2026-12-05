# Опись текстового цикла (разделы A-H)

Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**. Дата: 4 декабря 2026 года (4 December 2026).

Источник записи — восемь файлов разделов в этом каталоге (`dev/pointer_forms/helper/p2911/`):
`TEXT-CYCLE-A.md`, `TEXT-CYCLE-B.md`, `TEXT-CYCLE-C.md`, `TEXT-CYCLE-D.md`, `TEXT-CYCLE-E.md`,
`TEXT-CYCLE-F.md`, `TEXT-CYCLE-G.md`, `TEXT-CYCLE-H.md`. Эта сборка повторяет их дословно, байт в байт;
добавлены только заголовки разделов `## A.` … `## H.` и сводка сверху. Каждый раздел начинается со своей
исходной титульной строки `# TEXT-CYCLE …`. При любом расхождении первичны файлы разделов, не эта сборка.

## Сводка сверху

**a) Круговой проход «исходник → P0 → печать → P0» (C, A).** Инструмент расписки существует:
`steps/handoff/coder-20261129/coder-tools-20261129/p0_roundtrip.py` (C §1) — пять классов отказа/различия
(`REFUSED`, `REPARSE_REFUSED`, `PRINT_DIFFERS`, `NODES_DIFFER`, `SRC_DIFFERS`) плюс `ROUNDTRIP_OK`.
Записанный прогон по корпусу ОДИН — базовая линия 28 ноября (цитата в
`build2/coder-grammar-20261127/helper-g11/ROUNDTRIP-INVENTORY.md`; сам указанный лог
`baseline-01/roundtrip-pointer02.log` из `build2` исчез): CASES 472, PRINT_DIFFERS 11, REFUSED 49,
REPARSE_REFUSED 412 с кодом 18 — это и есть «частичный результат» критерия плана :481. Живых расписок с тех
пор НЕТ: ни одного файла `roundtrip*` где-либо под `build2/`, единственный `roundtrip.tsv` под `steps/` —
другой инструмент, в описи грамматического этапа для производственных расписок стоит «записи нет»
(`GRAMMAR-STAGE-STATUS.md:28`), а «665 расписок» — вердикты широкого прогона, не проход (C §4). Дым C §3
(5 файлов на пробнике Windows coder-ptrfix01, 4 Dec) воспроизводит базовую линию: печать1 каждого
ПРИНЯТОГО исходника отказывается читаться обратно — P0 error 18 «missing separator before quoted token» на
кавычках дампа `head="…"`; дамп — диагностика дерева P0, не текст LMX, поэтому ни один принятый исходник не
доходит до сравнения двух печатей или `ROUNDTRIP_OK`. Отдельно A §4: запись присваивания печатается
`:=: left right` — это не текст языка и обратно не читается (P0 error 6), тот же дефект, что записан у
старого поколения (`steps/tolmx-receivers-20261117.md:88–90`).

**b) Потери печати (A §4) и чего нет в дереве P0 (B §3).** Печать теряет: комментарии (в дереве P0 узла нет
вовсе — сбрасываются при сканировании); пустые строки и границы `---`/трейлеров (флаг `BLANK_AFTER` снимается
при сборке блока уровня); метки `{#MIX}` (на этом этапе пропуск разрешён, :488–489; Mix-Structure не
печатается); имена в обратных кавычках печатаются голыми — написанные байты принтеры этого поколения не
возвращают (план 26.3); байты строкового/символьного литерала — десятичными числами ряда, не записанным
литералом; пустые слоты не печатаются ни одним принтером; форматирование выражений растёт скобками и
разваливает фактические параметры. Дерево P0 хранит сырые байты атомов, головы кадров, флаги, метки Mix,
диапазоны (spans) и копию исходника, но не хранит: комментарии, границы пустых строк и `---`, байт `,`/`;`,
числа отступа, смещения трейлеров (B §2–§3) — раскладку исходника из одного дерева не восстановить.

**c) Сравнение графов и fromLmx (E, F).** Инструмента «два чистых графа → равно/не равно» НЕТ (F §1) — ни в
`l2_graph_tool.lm2`, ни в ядре (`lmx_graph.lm2`, `lmx_graph_run.lm2`); ближайшее — `lm_graph_check_parts_file`
(один файл строится дважды в разных аренах, печати сравниваются пословно через `strcmp`) и внешний читатель
лога GRAPH-BEFORE/AFTER (F §2). У комментариев нет носителя в чистом графе (F Ф3 п. 10: grep «comment» пуст,
построитель берёт только активные узлы), хотя норма требует совпадения комментариев (:491–492) — «норма
молчит» о носителе. `fromLmx`/`toLmx` — только записи каталога: `NORMATIVE_SYSTEM_CONTRACT;
IMPLEMENTATION_NOT_VERIFIED`, `cSymbol ""`, `executed 0` (E Э3), командного слова нет (проба E Э4).
Интеграция preflight в s5 изменилась против selfbuild: построитель зовёт только `lmx_graph_construct`, у
`lmx_graph_preflight` в дереве s5 нет вызывающего (E Э2) — опись `projects/graph-input.md:42` описывает
прежнее поколение.

**d) Размер корпуса (G).** ≈3 762 разбираемых исходника-кандидата по подсчёту G (723 `.lmx` парсер-сюиты +
820 графных фикстур `806 .lm3` + `14 .lm2` + 205 dyn + 21 лист-райтер + 1131 doc_examples + 184
spec/examples + 471 patterns + 207 соседних) — арифметика G по строкам его таблицы, НЕ записанный реестр;
«норма молчит» о перечне «актуального синтаксического корпуса» (G §2). Числа README устарели: заявлено
531 ожидание / 474 файла, по факту 556 строк / 499 путей (строки 2, 4, 17 таблицы G); 230 из 723 источников
парсер-сюиты без строки ожидания — проход по «всему корпусу» покрыл бы их впервые (G §3).

**e) Разделение H.** Расписка критерия (план :481) — расписка ГРАММАТИЧЕСКОГО этапа: парсер + построитель +
принтер графа в одном процессе (структура, роли, выражения, типы, значения, имена, `parent`, общие цели,
комментарии, диапазоны, позиции разделителей). Кодек состояния ядра §8 добавляет H4–H11: легальные таблицы
арены и дескрипторы вызовов/natives, непереносимость namespace/адресов стека, сохранение идентификаторов
модулей и входов, перепривязка natives по ABI, интернирование TypeRef с перенизанием, ширина/выравнивание
ABI, восстановление capacity — сегодня ни один прогон сравнения `p0`/`toLmx`-печатей их не доказывает и не
опровергает (H §4); они принадлежат этапу ядра. H12 — режим отказа кодека: читаемый диагностический дамп,
теряющий пустые элементы или безымянные циклы, кодеком не считается.
## A. The graph printers: `lmx_graph_dump*`, the print modes of `l2_graph_tool.lm2`, what each loses

# TEXT-CYCLE A — the graph printers: `lmx_graph_dump*`, the print modes of `l2_graph_tool.lm2`, what each loses

Helper (A/B/D worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan `next_core_tasks_v3.md` #source-roundtrip-after-parser-20261129 (:483–496; the criterion :481);
`docs/spec/LMX_semantics.ru.md` #source-codec (:2667–2674) and #from-lmx-contract (:2676–2679);
`docs/spec/kernel-implementation.ru.md` #codec (:1121–1143); `docs/spec/LMX_grammar.ru.md` #mix (:785–803);
`steps/tolmx-receivers-20261117.md`; `projects/graph-input.md` «Существующие входы построителя» (:39–50).
Companions: TEXT-CYCLE-B.md (what the P0 tree keeps), TEXT-CYCLE-D.md (the P0 tree → text print).

## Sources read (ACTIVE COPY, shadow_check on `build2/opus-lw/strings-check/tree-win` and `tree-linux`)

| file | role | checked by |
|---|---|---|
| `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2` | all graph printers | `shadow_check.py … tree-win` and `tree-linux`: SHADOWED → this copy is what both trees hold; byte-equal to both `tree-win/src/l2src/lmx_graph.lm2` and `tree-linux/src/l2src/lmx_graph.lm2` (`cmp`) |
| `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2` | the tool's command line and print modes | same: SHADOWED, byte-equal to both trees |
| `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2` | the emitted check print | SAME in tree-win, byte-equal to both trees |
| `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` | the P0 tree print | SHADOWED, byte-equal to both trees |
| `seed/linux/base/src/l1src/p0.h.lm1` | the P0 structures (from base; == `build2/opus-lw/stage-coder-ptrfix01/src/l1src/p0.h.lm1`, `cmp`) | shadow_check «from base»; `cmp` against the stage copy |
| `selfbuild/src/l2src/l2_graph_retype.lm2` | the `retype` mode (from base) | shadow_check «from base» |

`selfbuild/src/l2src/p0_text.lm2` is SAME in the tree (a text-port helper, no printer).

There is no `sys\toLmx` receiver yet: the section is titled «toLmx-like print (§8)»
(`dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:5055`); every print below is the diagnostic dump that
`steps/tolmx-receivers-20261117.md:7` already called the stand-in. Probes ran on the WINDOWS probe
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (invoked as `-- run|p0 …`);
receipts in `dev/pointer_forms/helper/p2911/probes/textcycle-ad/*.log`.

## 1. The entry points and their formats

| fact | file:line | checked by |
|---|---|---|
| `lmx_graph_dump(g, lmx, f)` — the checked entry; delegates to the by-level print | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6007` | read |
| `lmx_graph_dump_by_level(g, lmx, f, unchecked)` — builds the print index (`lmx_graph_print_add`+`lmx_graph_print_walk`), sets `g\printing`, prints the root through `lmx_graph_dump_child`; 0, or 1 when a cell is none of the graph's or, checked, a pointer's target lies in no slot | `lmx_graph.lm2:5987–6005` | read |
| `lmx_graph_dump_marked_by_level` — the same text between the lines `GRAPH-<mark>-BEGIN\n` … `GRAPH-<mark>-END\n`, then `fflush`; «what a check reads from a run's log» | `lmx_graph.lm2:6011–6021` | read + probe `tc_ad_print-run.log:2,10` and `:11,19` (markers around the text) |
| `lmx_graph_dump_marked` (checked) and `lmx_graph_dump_marked_unchecked` (native-L2 compile level: no target-in-slot check, writes the raw address) | `lmx_graph.lm2:6023–6030` | read; the unchecked choice at emit time `l2_graph_emit.lm2:3229–3231` |
| Callers: `run` prints BEFORE before the interpreter and AFTER after it (`lm_graph_run_file`); `check FILE` is the same with `runs = 0` | `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:215–255` (`:235`, `:248`), `:2188–2190` | read + every probe receipt |
| `lm_graph_dump_text` (emit side): the marked BEFORE text of a graph into an owned buffer | `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2:3393–3403` (`:3398`) | read |
| The emitted program's own check root prints BEFORE, runs N interpreter steps, prints AFTER (`lm_graph_check_root` is written into the L1 text; `lmx_graph_dump_marked` or `…_unchecked` by check level) | `l2_graph_emit.lm2:3229–3231`, `:3271` | read |
| `lmx_graph_dump` serves observations, not the codec: «Видимый текст дампа сам по себе её не устанавливает» | `projects/graph-input.md:49`; `kernel-implementation.ru.md:1142–1143` | norm |

## 2. The printer functions and the format each applies

### 2.1 Layout and structure (one field per line, 4 spaces per depth)

| fact | file:line | checked by |
|---|---|---|
| Indent = 4 spaces per depth | `lmx_graph.lm2:5057–5064` | read + probes (`Case:` body at 4 spaces) |
| `lmx_graph_dump_at` — the fields of one Structure, one per line: declaration records, absent places, leaves, typed places, bare ints, words, Frames, cycles; **an empty slot prints nothing** (`:5794–5797`) | `lmx_graph.lm2:5784–5907` | read |
| `lmx_graph_dump_frame` — one Frame/Structure at depth: fn/sub written form, named Frame as `head: fields` or as a block `head:` … `end: head`, an unnamed Lmx with a word first field as the operator form `word: fields`, an anonymous body between `---` lines, an expression-head application | `lmx_graph.lm2:5921–5983` (`---`: `:5971–5977`) | read |
| The block decision `lmx_graph_dump_block`: no statement word as head, and inside it a named place, a statement word, two Frames, or a Frame that is itself a block → block form; else the one-line `head: fields` | `lmx_graph.lm2:5648–5689` | read + probe `tc_ad_print-run.log` (`Case:` block) vs `tc_ad_token-run.log` (`u:` one line) |
| `lmx_graph_dump_fields` — fields from an index on one line, a space before each; empty slot skipped | `lmx_graph.lm2:5477–5492` | read |
| Cycle guard: the print path (chain of Structures being printed); a Structure met again prints by its name, or `...` when unnamed, and is not entered | `lmx_graph.lm2:5066–5099` (`dump_enter`, `dump_on_path`, `dump_again`) | read |
| fn/sub declaration in its written form: `fn: name (formals) return` + optional ` (` data `)` + body lines + `end: name`; formals separated by `; ` | `lmx_graph.lm2:5532–5616` (`:5581`, `:5587`, `:5614`) | read |
| Formal written form `T: name`, `T: name value`, `@: name T` (`lmx_graph_dump_formal`); a composed place without a value prints `T: name` (`lmx_graph_dump_absent_place`), an unnamed record of absence `nil: T` (`lmx_graph_dump_nil`, `:3505–3515`) | `lmx_graph.lm2:5503–5530`, `:5494–5501`, `:3507` | read + probe `tc_ad_places-run.log` (`int: e`, `int: two`) |
| Statement words that keep the one-line form: `if else while for until finally return call break continue redo merge` | `lmx_graph.lm2:5618–5624` | read |
| The record `return: @` prints in backticks: `` return: `@` `` | `lmx_graph.lm2:5948–5957` | read |
| The record of `return: @`'s operand form (operator `@` with an empty right edge) prints as the atom `@` | `lmx_graph.lm2:5437–5442` | read |

### 2.2 Tokens, values, leaves

| fact | file:line | checked by |
|---|---|---|
| `lmx_graph_dump_token` — the one token printer: computed TYPE pieces, square group `[a b]`, `sys\descriptor(T)`, records `(T: name …)`, ints by value, words by spelling, leaves `(T name text)`, typed numbers, scalars, applications, `(word fields)` groups | `lmx_graph.lm2:5249–5475` | read |
| A declaration record in a line position prints its head type's spelling then `:` then the fields (`T: name value`); in a token position the list form `(T: name value)` | `lmx_graph.lm2:5800–5819`, `:5313–5384` | read + probes (`int: a 2`; `(int hits 7)` in `tc_ad_native_body-run.log`) |
| A leaf in a line position: `T: name text`; in a token position: `(T name text)`, unnamed: the text alone (`lmx_graph_dump_leaf`, `lmx_graph_dump_leaf_as`) | `lmx_graph.lm2:3591–3640` | read + probe `tc_ad_native_body-run.log` (`(int hits 7)`) |
| A pointer leaf: `@T: name target`, without a value `@T: name`; `0` for null; targets in slots of the printed graph by path/address, a Structure outside every slot written whole at the first pointer; an unnamed absent pointer `(nil: T)` | `lmx_graph.lm2:3517–3589` | read + probe `tc_ad_token-run.log` (`@: p (@ t)`); the whole-Structure write in `tc_ad_arrrefs-run.log` (`@: Observed ((int len1 0) …)`) |
| Scalar canonical spellings (read back to the same type and value): `NU NL NUL NLL NULL`; `double` the shortest `%.*g` strtod reads back, with `.0` when the text has no `. e n i`; `float` + `f`; `flong` + `L` (`lmx_graph_scalar_text`) | `lmx_graph.lm2:3642–3646` (function `:3647`) | read |
| A typed place of a literal row: `row: name text` (`lmx_graph_dump_typed`) | `lmx_graph.lm2:3133–3146` | read |
| `[]int` value: decimal list `[1 2 3]` inside the record; `[]char` value: **byte numbers**, «the written form of the literal is not restored (the prerequisite П1 of the names, 2026-11-28)»; dense Array elements each by their description's text | `lmx_graph.lm2:5326–5382` (`char`: `:5340–5355`) | read |
| Square group `[...]` prints so, empty included, fields space-separated | `lmx_graph.lm2:5282–5306` | read |
| Description spelling, one prefix per level: `@@int`, `[][5]char`, `[]@@@`, a model by its name, a row, `c.X` (`lmx_graph_dump_type_head`) | `lmx_graph.lm2:5197–5247` | read + probe `tc_ad_arrrefs-run.log` (`sys\descriptor([][]@@@)`) |
| Selector component boundary: quoted in backticks (with internal backticks doubled) when the first byte is a digit or any byte is outside `A-Za-z0-9_.`; otherwise bare (`lmx_graph_dump_selector_name`) | `lmx_graph.lm2:5150–5177` | read |
| Selector: occurrence `[N]name`, computed `[expr]name`, else the token (`lmx_graph_dump_selector`) | `lmx_graph.lm2:5179–5195` | read |
| Selector head keeps the visible path/index spelling: `a\b`, `a[i]` (`lmx_graph_dump_head`); with spaces around `\` in the printed record form | `lmx_graph.lm2:5726–5753` | read + probe `tc_ad_native_body-run.log` (`(Log \ hits)`) |
| Explicit application: `head(actual; actual)` with `; ` between actuals, empty actuals included (`lmx_graph_dump_application`); named Frames keep their own representation (`lmx_graph_application_parts`) | `lmx_graph.lm2:5755–5775`, `:5691–5724` | read + probe `tc_ad_token-run.log` (`data\u((3); (4))`) |

### 2.3 The print's index of targets (paths of pointers, elements)

| fact | file:line | checked by |
|---|---|---|
| Every value a slot of the printed graph holds is indexed with its first slot in print order (`lmx_graph_print_add`/`walk`/`find`) | `lmx_graph.lm2:3148–3253` | read |
| A pointer's target: path from the nearest named segment visible from the pointer (`lmx_graph_print_path`, visibility `lmx_graph_print_visible` `:3269`); a declared name stands bare when visible from the pointer's place, else `@(path\name)` (`lmx_graph_print_declared` `:3315–3333`) | `lmx_graph.lm2:3350–3427` | read + probe `tc_ad_arrrefs-run.log` (`@: Observed` written whole, then by path) |
| An element of a dense Array a slot holds: `@(path[i][j])`, indices row by row (`lmx_graph_print_element`, `lmx_graph_print_indices`); several open axes → no spelling (0, the caller falls through) | `lmx_graph.lm2:3466–3503`, `:3429–3464` | read |
| A live primitive no slot holds: the program destroyed the graph — the checked print writes the message and answers 1; the unchecked print writes the raw address | `lmx_graph.lm2:3574–3583` | read |

## 3. The print modes of `l2_graph_tool.lm2` (active copy)

| mode | what it prints | file:line | checked by |
|---|---|---|---|
| `check FILE` | build+preflight only, then the marked graph (BEFORE only) | `l2_graph_tool.lm2:2188–2190` → `lm_graph_run_file` | read |
| `run SOURCES [COUNT] [ENTRY]` | `GRAPH-BEFORE-BEGIN/END`, the interpreter N times, `GRAPH-AFTER-BEGIN/END` on stdout | `l2_graph_tool.lm2:215–255` | read + every `*-run.log` |
| `emit|emit-check SOURCES OUT.lm1 native|forced [COUNT] [ENTRY]` | emits L1; emit-check carries the marked BEFORE text (`lm_graph_dump_text`) and, in the emitted check root, BEFORE/AFTER prints of the unit at run time | `l2_graph_tool.lm2:2217–2238`; `l2_graph_emit.lm2:3229–3271`, `:3390–3403` | read |
| `p0 FILE [lower-types] [flags|nodes|boundaries|bounds]` | mode 0: the parser's own tree print byte for byte (`lm_p0_dump_alloc`); 1 `flags`: adds ` ##` + node flags `[…]` + Frame/trailer flags `{…}`; 2 `nodes`: adds the span `@offset+length line:column`; 3 `boundaries`: one row per bounded form `KIND ROUTE HOW open close next token anchor`; 4 `bounds`: checks the rows against the bytes and the tree | `l2_graph_tool.lm2:309–314`, `:398–407`, `:504–546`, `:582–599`, `:840` | read + probes `tc_ad_print-p0flags.log`, `tc_ad_print-p0nodes.log` |
| `p0 FILE parts [each:]lines|bytes|offsets:k1,k2,…|chunk [lower-types] [flags|nodes|boundaries] [waits] [deep]` | the same tree/print of a reading in parts; `check FILE parts HOW` compares the graph prints word for word and writes the last line `GRAPH-PARTS parts N need-more M readings R equal E` | `l2_graph_tool.lm2:1706–1735`, `:1737–1754`, `:1916` | read |
| `groups ROOT LIST NEW_OUT` | per file, rows `file kind metadata offset line column flags head` of every sole group (frame/trailer with one plain field), Mix payload counted as metadata; last line `GROUP-REPORT files groups failed` | `l2_graph_tool.lm2:1937–2085` (`:2022`, header `:2047`) | read |
| `retype --dry|--write ROOT LIST [REPORT]` | the typed-notation rewrite pass over a file list (no graph print) | `selfbuild/src/l2src/l2_graph_retype.lm2:585–640` | read |
| `intern` | the intern witness lines `INTERN-CHECK <what> PASS|FAIL` | `l2_graph_tool.lm2:2087–2096` | read |

## 4. What each print loses (against the roundtrip criterion :483–496 and #source-codec :2672)

Probes: sources with a full-line and a tail comment, a blank line, a `{color: red}` mark, a call with `;`,
a backquoted name, a group body. Receipts `dev/pointer_forms/helper/p2911/probes/textcycle-ad/`.

| loss | evidence | norm state | file:line of the losing printer |
|---|---|---|---|
| Comments (full-line and tail) — no node in the tree, so nothing in any graph print | probe `tc_ad_print-run.log`: `# …` lines absent from BEFORE | the book requires «комментарии» in the output (:2672) and the criterion lists «комментарии» (:491–492) — **a real gap, nothing in the graph carries them** (see TEXT-CYCLE-B) | whole family; root cause in the P0 tree (B) |
| `{#MIX}` marks — the Mix Structure is not printed | source `tc_ad_print.lmx:4` (`{color: red}`) → `tc_ad_print-run.log:3–9` has no line for it | allowed at this stage: «toLmx пропускает метки {#MIX}» (:488–489); «Повтор с метками» later (:495) | `lmx_graph_dump_at` has no Mix branch (`:5784–5907`) |
| Blank lines and `---`/trailer boundaries of the source — nothing between the printed fields | probe `tc_ad_dash-run.log` (`---` and a blank line → three adjacent lines) | «Форматирование вставляет пустые строки только на задуманных границах полного корня документа» (:2672) — **норма молчит about which boundaries; the current print inserts none** (no `\n\n` in the printer) | `lmx_graph_dump_at`/`dump_frame` |
| Empty slots of a Structure — «An empty slot is no field: nothing is printed for it» | code fact | the codec requires «пустые элементы» (:1124) and the book (:2674) — **a gap against the codec** | `lmx_graph.lm2:5794–5797`, `:5452–5468`, `:5477–5492` |
| Written formatting of expressions: parens grow (`int: s (1 + 2)` → `int: s ((1 + 2))`; `@: p @t` → `@: p (@ t)`); actuals become separate applications (`f(1; 2)` → `f: (1) (2)` as a statement, `data\u((3); (4))` in a path); `u: (x; y)` body → `u: ((x) (y)) ((:= x x))` | probes `tc_ad_token-run.log`, `tc_ad_anon-run.log`, `tc_ad_print-run.log` | «Остальной текст может отличаться только форматированием» (:489) — these are group-order/boundary spellings, the criterion needs «границы группировки» (:2672); the reader must give the same graph — see the roundtrip gap below | token/application printers `:5253–5475`, `:5757–5775` |
| The assignment record prints as `:=: left right`, which is **not language text**: reading the printed text back refuses (P0 error 6 «unexpected character in field list» at the `:=:` head) | probe `tc_ad_rt.lmx` (the BEFORE body of `tc_min.lmx`) + `tc_ad_rt-p0.log:5` | breaks the criterion «исходник → P0 → печать → P0» (:481) — the same defect `tolmx-receivers-20261117.md:88–90` recorded for the old generation | `lmx_graph_dump_frame` operator form `:5978–5982`, token form `:5443–5474` |
| A name written in backticks prints bare (`int: `x` 11` → `int: x 11`); the builder of this generation unwraps the exact token at the name boundary (a second bare `x` refuses the build) | probe `tc_ad_quoted-run.log` (build answer 2, «a second declaration of the variable 'x'»), `tc_ad_quoted-p0.log` (the tree keeps `` `x` ``) | plan 26.3 / `design/names-identity/DESIGN-NAMES-IDENTITY.md:66–72` — the printers must return the written bytes; **not yet true of this generation** | name boundary in the builder (`projects/graph-input.md:12`); printers print `lmx_graph_name_of` text (`:5319–5325`, `:5897–5901`) |
| A string literal's bytes print as decimal numbers of the char row, not as the written literal | code fact (:5340–5355, comment) | the codec restores «содержимое литералов» (:2672) — the value round-trips, the written spelling does not; «Восстановить факт прежнего цитирования можно лишь из сохранившегося исходника» (`projects/graph-input.md:15`) | `lmx_graph.lm2:5340–5355` |
| Group order/boundaries of one written call: the one-line statement form prints each actual as its own application `f: (1) (2)`; the written `;` boundary survives only in the explicit application form `head(a; b)` | probe `tc_ad_print-run.log` vs `tc_ad_token-run.log` | the criterion needs «позиций возврата у разделителей» (:481) at P0 and equal structure after re-read; the printed form re-reads to the same two actuals (one application) — **structure survives, spelling differs more than formatting** | `lmx_graph_dump_application` `:5757–5775` |

## 5. Known print mismatches (recorded, with the migration pointer)

| mismatch | old print | current print | file:line | checked by |
|---|---|---|---|---|
| The bounded pointer count of an Array prefix type: gold prints `[][]@(3)` (and the declaration of absence `([][]@(3): arr)`), the current print composes the counter into the axes `[][]@@@` and, after the Array-instance rule, prints the declaration as an instance `([][]@@@: arr [])` | `selfbuild/tests/graph/address_array_type_refs.expected:3–4,7–8` | `tc_ad_arrrefs-run.log:3–6` (`sys\descriptor([][]@@@)`), `:9–10` (`([][]@@@: arr [])`) | `lmx_graph_dump_type_head` `:5216–5230` (axes or `@` prefixes, one per level) | probe + `dev/pointer_forms/sonnet/p2912/STEP2-SET-ROWS.md` row 1 («печать меняется на печать экземпляра») + `dev/pointer_forms/helper/p2911/SQUARE-C.md:71` |
| `:=:` line form does not re-read (P0 6) | same in the old generation (`tolmx-receivers-20261117.md:88–90`) | unchanged, probe `tc_ad_rt-p0.log:5` | `lmx_graph.lm2:5978–5982` | probe |
| Paren growth on every pass (old generation item, `tolmx-receivers-20261117.md:92–94`) | `(@ x)` → `((@ x))` | the parens are now the record/group list form and are stable BETWEEN prints (BEFORE == AFTER in every probe), but still differ from the written source | `lmx_graph.lm2:5319–5384`, `:5448–5473` | probes (BEFORE == AFTER everywhere) |
| A place declared without a value printed without its value after a write (old generation, `tolmx-receivers-20261117.md:95–96`) | `int: a` | fixed by the leaf writer: AFTER prints `@: Log ((int hits 7) (int seen 11))` after the writes | `lmx_graph_dump_leaf_as` `:3596–3635` | probe `tc_ad_native_body-run.log:3,7` |
| `private:` not printed (old generation, `:97`) | absent | printed as the block `private:` … `end: private` in this generation | `lmx_graph_dump_frame` block route `:5940–5947` | probe `tc_ad_places-run.log:3–5` |
| Empty slots and unnamed cycles of the source graph (codec :1124) | not printed | still not printed (`:5794`); unnamed cycles print `...` | `lmx_graph.lm2:5090–5099` | code + norm |

## 6. «Норма молчит» (collected)

- Which «задуманные границы полного корня документа» get empty lines (:2672): the current print inserts none.
- The written spelling of a char/string literal: the codec restores the value; whether the printer must return
  the written literal form is not said (the П1 prerequisite says it cannot, without the source).
- The printed form of a leading Mix line and of a string mark: skipped at this stage (:488), the binding rules
  come with MIX acceptance (:495, `LMX_grammar.ru.md#mix:797–801`).
- The `---` print for an anonymous body is a printer convention (:5971–5977); which written forms produce an
  anonymous body is not fixed by the norm.

## B. What the P0 tree keeps for printing, and what it does not have

# TEXT-CYCLE B — what the P0 tree keeps for printing, and what it does not have

Helper (A/B/D worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan #source-roundtrip-after-parser-20261129 (:483–496; the criterion :481);
`docs/spec/LMX_semantics.ru.md` #source-codec (:2672); `docs/spec/LMX_grammar.ru.md` #mix (:785–803);
`projects/graph-input.md:45` (the P0 document owns the source copy, the tree and the diagnostics).
Sibling: TEXT-CYCLE-A.md (the graph printers), TEXT-CYCLE-D.md (the tree print).

## Sources read (ACTIVE COPY)

| file | role | checked by |
|---|---|---|
| `seed/linux/base/src/l1src/p0.h.lm1` | the P0 structures (from base) | shadow_check «from base» on `tree-win`; `cmp` == `build2/opus-lw/stage-coder-ptrfix01/src/l1src/p0.h.lm1` (485 lines) |
| `seed/base/src/l1src/p0.h.lm1` | the Windows seed copy (477 lines) | `diff` against the linux copy: only `LM_P0_TYPE_*` (:31–34), `LM_P0_NODE_BLANK_AFTER` (:38–39) and two prototypes (:458–459) extra in the linux copy — no structure difference for B below except BLANK_AFTER |
| `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` | the parser that fills the tree | shadow_check SHADOWED == tree-win == tree-linux |
| `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2` | the tool's `flags`/`nodes` views of the tree | SHADOWED == both trees |

Probes: `dev/pointer_forms/helper/p2911/probes/textcycle-ad/` (`tc_ad_print*`, `tc_ad_dash*`, `tc_ad_slice*`,
`tc_ad_quoted*`), binary `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`.

## 1. The structures (the document and its nodes)

`seed/linux/base/src/l1src/p0.h.lm1`, cited as `p0.h.lm1:N`.

| structure | fields | file:line |
|---|---|---|
| `LmP0Document` | `source`, `source_length` (**the document owns a copy of the source**), `root`, `diagnostic`, four own arenas (source/token/tree/diagnostic), `frozen`, the nested-document group fields, the boundary probe, and the parts-stream state | `p0.h.lm1:371–401` (source copy `:372–373`) |
| `LmP0Node` | `kind`, `flags`, `span`, `as` (structure/frame/atom), `marks` (the Mix marks of a string atom), `atom_char` | `p0.h.lm1:172–182` (`marks` + comment `:177–181`) |
| `LmP0Structure` | `first_field`, `last_field`, `field_count`, `trailer` | `p0.h.lm1:146–151` |
| `LmP0Field` | `value` (a node), `next` — **the field order of the source is the list order** | `p0.h.lm1:184–187` |
| `LmP0Frame` | `head` (text), `flags`, `body`, `trailer` | `p0.h.lm1:159–164` |
| `LmP0Trailer` | `spelling` (text), `flags`, `body` — «a trailer is no node» | `p0.h.lm1:153–157`; the no-offset fact `l2_graph_tool.lm2:601–603` |
| `LmP0Text` | `data` (into the document's own source/token memory), `length` — **raw written bytes** | `p0.h.lm1:127–130` |
| `LmP0Span` | `line`, `column`, `offset`, `length` | `p0.h.lm1:132–137` |
| `LmP0Diagnostic` | `code`, `line`, `column`, `message[256]` | `p0.h.lm1:139–144` |
| `LmP0BoundaryRow`/`LmP0BoundaryProbe` | kind/route/how, `open_at close_at next_at token_at anchor_at` in ROOT-document bytes — only when the parse was asked to observe (`lm_p0_parse_file_observed`); «An ordinary document holds 0 there and keeps no row» | `p0.h.lm1:200–229` (`:223–224`), `:390–393` |
| node kinds | `STRUCTURE 1, FRAME 2, ATOM 3, DISABLED 4` | `p0.h.lm1:5–8` |

## 2. What the tree KEEPS for printing

| fact | where | file:line | checked by |
|---|---|---|---|
| **Raw written bytes of every atom**, outer quotes included: atom `` `x` `` and atom `x` are two different texts; `"""a""""b"""` keeps all its quote bytes | `LmP0Text.data/length`; the print shows them raw (`lm_p0_dump_text`) | `p0.h.lm1:127–130`; `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2:8542–8548` | probe `tc_ad_quoted-p0.log` (`atom "`x`"` vs `atom "x"`), `tc_ad_quotes3-p0.log:12` (atom `""""a""""b""""` for the written `"""a""""b"""`) |
| **Frame head text** as written, path tokens whole: `head="data\`x`"`, `head="m[1]"`, `head="k[0][1]"` | `LmP0Frame.head` | `p0.h.lm1:160` | probes `tc_ad_quoted-p0.log`, `tc_ad_slice-p0.log` |
| **Node flags** (table 0): `INACTIVE MIX POSITIONAL_SKIP SEPARATOR_AFTER DOCUMENT STRING_MARK SQUARE POSTFIX SLICE_SEPARATOR SEMICOLON_AFTER` and the private `BLANK_AFTER` | `LmP0Node.flags` | `p0.h.lm1:18–39` | probe `tc_ad_print-p0flags.log` (`[MIX]`, `[DOCUMENT]`, `[SEP]`, `[SEMICOLON]`, `[SQUARE]`) |
| **Frame flags** (table 1): `COLON COMPACT INLINE_BODY SEPARATOR_CLOSED DELIMITER_CLOSED ASSIGN SOLE_GROUP DEPTH` | `LmP0Frame.flags` | `p0.h.lm1:9–17` | probe `tc_ad_print-p0flags.log` (`{COLON INLINE}`, `{COMPACT}`, `{INLINE ASSIGN}`, `{COLON}`) |
| **Trailer flags** (table 2): `TAIL_CUTTER COLON DELIMITER_CLOSED SOLE_GROUP`; the trailer spelling text (`end`, `return`, `until`, `---`) and its body fields | `LmP0Trailer` | `p0.h.lm1:40–43`, `:153–157` | probe `tc_ad_print-p0flags.log` (`Tail cutter trailer spelling="end" fields=1 ## {CUTTER COLON}`) |
| **Separators as field marks, not nodes**: a `,` or `;` sets `SEPARATOR_AFTER` on the field before it; a `;` additionally sets `SEMICOLON_AFTER` («a semicolon closes a segment at this level»); «spacing is style, a separator is a boundary» — the separator byte itself is NOT stored | flags set in the field loop | `p0.h.lm1:21–22`, `:36–37`; `p0_parser.lm2:4341–4343`, `:4360–4364` | probe `tc_ad_print-p0flags.log` (`structure fields=1 ## [SEMICOLON]` + `atom "1" ## [SEP]`) |
| **Mix marks as real nodes in field order** (a mark between two declarations stands between them in the Structure); a mark inside a string atom is kept in the atom's `marks` Structure, one node per correct mark, with `STRING_MARK` and `atom_char` = the number of the atom's CHARACTERS before the mark | `LmP0Node.flags`, `marks`, `atom_char` | `p0.h.lm1:26–28`, `:177–181`; `p0_parser.lm2:2645` (`lm_p0_scan_string_marks`), `:8652–8659` (the print) | probe `tc_ad_print-p0flags.log` (`MIX structure fields=1` between the two `int` frames); the flags view names it in `l2_graph_tool.lm2:428–432` |
| **Nested-document membership**: a root field of a nested document (a bracket group's own items, a Mix mark's content) carries `DOCUMENT` and is passed by the outer passes; the nested document keeps its group indent/dots in the document record | `DOCUMENT`, `LmP0Document.group*` | `p0.h.lm1:23–25`, `:382–389` | probe `tc_ad_print-p0flags.log` (`frame head="color" … ## [DOCUMENT]`) |
| **Spans of every node**: offset+length in bytes and line:column (`@22+27 2:1`) — printed only by the tool's `nodes` mode; the ordinary print and the parser's own print do NOT show them | `LmP0Span` | `p0.h.lm1:132–137`; tool `l2_graph_tool.lm2:312–313`, `:399–407` | probe `tc_ad_print-p0nodes.log` |
| **Slices**: the `[...]` after a head is its own bounded level; a colon with no open question is `SLICE_SEPARATOR` (`::` is two), a third is refused; an index with neither is spliced flat | node flags | `p0.h.lm1:35`; `p0_parser.lm2:2949–2953` | read |
| **Square/postfix marks**: `SQUARE` on the `[...]` group node, `POSTFIX` on a postfix mark | node flags | `p0.h.lm1:29–30` | probe `tc_ad_slice-p0flags.log` (`Square structure … [SQUARE]`) |
| **Trailers with roles** (for the bounds mode): `end` / `return` / `until` / dash cutter, `LM_P0_TRAILER_ROLE_*` | role helpers in the parser | `p0.h.lm1:50–54`; `p0_parser.lm2:390–400` | read |
| **Boundary rows** (observation on request): one row per round/square/Mix form with `open_at close_at next_at token_at anchor_at` in root bytes — this is where «positions of return at separators» live, but only when the parse is observed; an ordinary document keeps none | `LmP0BoundaryRow/Probe` | `p0.h.lm1:200–229` (`:223–224`) | read; printed by `p0 … boundaries` (`l2_graph_tool.lm2:582–599`) |
| The **source copy itself** stays in the document (`source`, `source_length`) while the document lives — a printer can re-read the bytes of any span from it | `LmP0Document` | `p0.h.lm1:372–373` | read; the `.lm2` build releases the document after the build (`l2_graph_tool.lm2:1741–1744`) |

## 3. What the tree does NOT have

| absence | evidence | file:line | checked by |
|---|---|---|---|
| **Comments**: no node, no flag, no record anywhere in the tree; a comment exists only as a layout token during the scan (`LM_P0_LAYOUT_TOKEN_COMMENT`) and is dropped | probe `tc_ad_print.lmx` (a full-line and a tail comment) → `tc_ad_print-p0flags.log` shows exactly 4 fields, no trace; the parser's print never emits a comment line | `p0.h.lm1:78`; the whole `LmP0Node`/`LmP0Structure` have no comment field (`:146–187`) | probe + structures |
| **Blank lines and `---` separators**: no node and no surviving flag. `BLANK_AFTER` (1024U) is set on a field and then consumed while assembling the block at this level — the flag is removed from the tree (header: «Private stream boundary consumed while assembling the block at this level») | probe `tc_ad_dash.lmx` (`---` and a blank line) → `tc_ad_dash-p0flags.log`: three plain frames, no flag; `p0_parser.lm2:6480` sets it, `:2907–2939` strips it | `p0.h.lm1:38–39`; `p0_parser.lm2:2907–2939`, `:6480` | probe + code |
| **The written indent and dot level of a line**: the level is expressed by the tree shape only; no per-node level field. The indent/dot stacks are stream state (`LmP0IndentStack`, `LmP0LayoutScan`), not tree data | structures | `p0.h.lm1:242–246`, `:287–328` | read |
| **Which written form a body had** beyond the frame flags: `INLINE` vs indented lines, `COMPACT` vs block, the colon's presence — kept as flags; the exact whitespace and line breaks between fields are not kept (only spans let a printer recover them from the source copy) | flag list + spans | `p0.h.lm1:9–17`, `:132–137` | read |
| **The `,` vs `;` byte**: only the two flags distinguish them; the byte itself is not stored (a printer that lost the source cannot tell which was written when both flags are set) | the setting code stores no byte | `p0_parser.lm2:4341–4364` | read |
| **Trailer positions**: «a trailer is no node: its spelling is a copy in the document, so the tree keeps no offset for it, and its target is no node either» | the tool comment | `l2_graph_tool.lm2:601–603` | read |
| **The number/spelling normalizations**: nothing is normalized — atoms keep the written bytes (`0U`, `1.5`, quoted names); normalization happens later, in the builder | probes (`atom "0U"` in fixtures) | `p0.h.lm1:127–130` | read |
| **Mix mark binding** (which item a leading mark continues in): only the observed boundary row carries `anchor_at`, and only with the probe on; the ordinary tree has no anchor | `LmP0BoundaryRow.anchor_at` | `p0.h.lm1:210–219` | read |

## 4. Consequence for the text cycle (A + D)

The tree can give a printer: field order, raw token bytes, frame/trailer shapes, separator and Mix marks,
spans (from which line breaks and indentation can be recovered, with the source copy for exact bytes).
It cannot give: comments, blank-line and `---` boundaries, the `,`/`;` byte, the indent numbers.
So «исходник → P0 → печать» cannot restore the source's layout from the tree alone; the criterion's
«совпадение структуры, диапазонов исходных вхождений при первом разборе и позиций возврата у разделителей»
(:481) is reachable only with spans (the `nodes` view) and the boundary observation (`boundaries`),
and the comments fail already at the tree (they never reach any printer) — the same gap TEXT-CYCLE-A.md §4
records on the graph side.

## C. The `p0_roundtrip.py` tool: mechanics, printer, receipt status

# TEXT-CYCLE C — the `p0_roundtrip.py` tool: mechanics, printer, receipt status

Helper (C/G/H worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan `next_core_tasks_v3.md` #source-roundtrip-after-parser-20261129 (:483–501; the criterion :481);
`docs/spec/LMX_semantics.ru.md` #source-codec (:2667–2675), #from-lmx-contract (:2676–2680);
`docs/spec/kernel-implementation.ru.md` #codec (:1121–1143). Sibling: TEXT-CYCLE-D.md (the tree print itself).

## 1. What the tool does

| факт | файл:строка | чем проверено |
|---|---|---|
| The tool is «Round trip of the P0 print: source → P0 → print → P0 (→ print), for a parser corpus», «Working tool of coder (2026-11-27). Read-only for the corpus; writes only under OUT_DIR» | `steps/handoff/coder-20261129/coder-tools-20261129/p0_roundtrip.py:1–2` | Read |
| Usage: `p0_roundtrip.py GRAPH_EXE CORPUS_DIR OUT_DIR` | `p0_roundtrip.py:3`, `:20` | Read |
| Corpus selection: `sorted(n for n in os.listdir(corpus) if n.endswith(".lmx"))` — the `.lmx` names of ONE directory, flat, non-recursive | `p0_roundtrip.py:23` | Read |
| Per file it runs the parser three ways: `GRAPH_EXE 0 entry 0 -- p0 SRC` (print1), `-- p0 PRINT1` (print2), `-- p0 SRC nodes` and `-- p0 PRINT1 nodes` (node records of both) | `p0_roundtrip.py:10–12`, `:28`, `:38`, `:42–43` | Read |
| Comparisons: byte equality `src == print1`, `print1 == print2`, `nodes(src) == nodes(print1)` | `p0_roundtrip.py:40–44` | Read |
| Classification per file: `REFUSED` (rc1 ≠ 0) / `REPARSE_REFUSED` (rc2 ≠ 0) / `PRINT_DIFFERS` (print1 ≠ print2) / `NODES_DIFFER` / `SRC_DIFFERS` / `ROUNDTRIP_OK` | `p0_roundtrip.py:30–57` | Read |
| Receipts written under OUT_DIR only: `print1/<case>.txt` and one `roundtrip.tsv` (columns `case class rc1 rc2 src_eq_print1 print1_eq_print2 nodes_eq rc_nodes sha err1 err2`); stdout gets `CASES N` and one line per class | `p0_roundtrip.py:21`, `:35–37`, `:59–68` | Read |

So the tool's "text cycle" is: source → the parser's own P0 print → re-parse of that print → its print, plus a
node-record equality between the first parse and the re-parse. It is the instrument for the criterion's
«производственные расписки `исходник → P0 → печать → P0`» (plan :481), not for the norm's `toLmx`/`fromLmx` graph
cycle — the tool never builds a graph and never calls `toLmx`; «норма молчит» about which print the P0 receipt uses,
and this tool uses the parser's own dump print (§2).

## 2. Which printer it uses

| факт | файл:строка | чем проверено |
|---|---|---|
| `p0 FILE [lower-types] [flags|nodes|boundaries|bounds]` is dispatched at `lm_graph_main`; the words after the file are parsed by `lm_graph_p0_command`, each at most once, anything else = usage error | `selfbuild/src/l2src/l2_graph_tool.lm2:4951–4952` (dispatch), `:4360` (`fn: lm_graph_p0_command`), `:4378` (`nodes`) | Read |
| Mode 0 (no word) = «the parser's own, byte for byte»: `lm_graph_p0_file` prints `lm_p0_dump_alloc(doc)` to stdout | `l2_graph_tool.lm2:3186` (comment), `:3187` (`fn: lm_graph_p0_file`), `:3224–3226` (mode 0 branch) | Read |
| Mode 2 (`nodes`) = the node-record tree of `lm_graph_nodes_node` (kind class, head/body/fields, marks) | `l2_graph_tool.lm2:4377–4380` (mode := 2), `:3150–3184` (`lm_graph_nodes_node`) | Read |
| The dump is the P0 TREE diagnostic (`structure fields=N` / `frame head="…" body=…` / `atom "…"`), not LMX source text | `selfbuild/src/l2src/p0_parser.lm2:8686–8706` (`lm_p0_dump_alloc`), dump writer `lm_p0_dump_node` `:8644` | Read; smoke below |
| Windows probe artifact: the console print is CRLF (C text mode) and the self-check line `l2_eternal_driver: N checks, M roots` lands on STDOUT; on the Linux producers that line goes to stderr (the same-tree tool filters it there) | observed on the probe run; contrast `steps/handoff/coder-20261129/coder-tools-20261129/p0_same_tree.py:17` (strips `l2_eternal_driver` from stderr) | Run, `2>/dev/null` vs `2>&1 >/dev/null` |

## 3. Smoke sample (5 files, the Windows probe; the whole corpus NOT run per the task)

Probe binary: `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`
(1 867 749 bytes, mtime 4 Dec 2026 13:42 — the newest Windows `graph_trans-prod.exe` in `build2`,
the accepted stage of commit 47f6f8a11 «665 of 665 verdicts equal coder-ptrfix01 by name»).
Corpus: a 5-file copy of `tests/parser/current` sources in a temp dir (the tool is flat-dir).
Run: `python -I steps/handoff/coder-20261129/coder-tools-20261129/p0_roundtrip.py <EXE> <CORPUS> <OUT>`.

Result: `CASES 5 / REFUSED 2 / REPARSE_REFUSED 3` — full receipt saved at
`dev/pointer_forms/helper/p2911/probes/textcycle-c/roundtrip.tsv` (+ `print1/`):

| case | class | rc1 | rc2 | nodes | err |
|---|---|---|---|---|---|
| call_line_bracket_in_string.lmx | REPARSE_REFUSED | 0 | 1 | 0/1 | `P0 parse error 18 at 2:14: missing separator before quoted token` |
| call_line_string_with_paren.lmx | REPARSE_REFUSED | 0 | 1 | 0/1 | `P0 parse error 18 at 2:14: missing separator before quoted token` |
| empty_vertical_body.lmx | REPARSE_REFUSED | 0 | 1 | 0/1 | `P0 parse error 18 at 2:14: missing separator before quoted token` |
| group_two_level_drop_refused.lmx | REFUSED | 1 | — | — | `P0 parse error 13 at 5:5: source level decrease must be one step unless a tail cutter is used` |
| parenthesis_fence_trailing_text_refused.lmx | REFUSED | 1 | — | — | `P0 parse error 26 at 4:5: dash delimiter line must contain only the dash fence, whitespace, or a line comment` |

Mechanics observed: the two genuine refusal sources classify REFUSED as designed; every accepted source produces a
print1 that P0 refuses to re-read. print1 of `empty_vertical_body` is
`structure fields=1` / `  frame head="receiver" body=structure fields=0` (+ CRLF, + the `l2_eternal_driver` line on
stdout); error 18 fires at line 2 col 14 — the quote of `"receiver"` directly after `head=`. The tree dump is not LMX
text, so on this build the chain never reaches `PRINT_DIFFERS`/`NODES_DIFFER`/`SRC_DIFFERS`/`ROUNDTRIP_OK` for
accepted inputs, and the `nodes` equality leg fails for the same reason (the re-parse refuses). This reproduces the
recorded baseline (§4: REPARSE_REFUSED 412 of 423 positive, error 18). It also means the «P0 → печать → P0»
receipt needs either a printer whose output is re-readable or a comparison of the printed forms as trees; the norm
does not name the print for this receipt («норма молчит»), and the graph-level cycle of the norm
(`toLmx` → `fromLmx`, plan :489–496) is a different, unimplemented path.

## 4. Receipt status — ONE recorded corpus run, quoted; its log file is gone; nothing newer

| факт | файл:строка/путь | чем проверено |
|---|---|---|
| A recorded BASELINE run of this tool exists (a quotation, not this worker's run): «`build2/coder-grammar-20261127/baseline-01/roundtrip-pointer02.log:1-4` — CASES 472, PRINT_DIFFERS 11, REFUSED 49, REPARSE_REFUSED 412, exit 0: печать дерева отличается от исходника в 11 случаях, повторный разбор печати отказывает в 412 из 423 положительных (код 18 — coder, G2 поправка 3)» | `build2/coder-grammar-20261127/helper-g11/ROUNDTRIP-INVENTORY.md` (§ «Базовая линия roundtrip»; Request ID SOL-HELPER-P0-PRINT-INVENTORY-20261128, 28 Nov) | Read |
| The cited log file NO LONGER EXISTS: the directory `build2/coder-grammar-20261127/baseline-01/` is absent from build2 (reorganized after 28 Nov), though coder's own tools still reference it | `ls build2/coder-grammar-20261127/baseline-01/` → No such file or directory; references: `steps/handoff/coder-20261129/coder-tools-20261129/g1_accept.sh:17`, `steps/handoff/coder-20261129/designs/DESIGN-G1.md:43` | Run/Read |
| The recorded 412 REPARSE_REFUSED of 423 positive cases (error 18) matches this worker's 5-file smoke on `coder-ptrfix01` (4 Dec): every accepted source re-parses as REFUSED with error 18 — the tree print is not re-readable LMX, and this has been so across the generations | §3 above; `build2/coder-grammar-20261127/helper-g11/ROUNDTRIP-INVENTORY.md` («код 18») | Read + Run |
| The same inventory records WHY a byte-in-byte roundtrip cannot work on the tree print (lost differences: layout style/dots/blank lines/CRLF, comment text, `===` block fence, `end:` target name, `%` byte, `,`/`;` distinction, `---` closer not stored at all) and lists the minimal tree additions a v3 printer would need | `build2/coder-grammar-20261127/helper-g11/ROUNDTRIP-INVENTORY.md` (§ «Потерянные различия», § «Замечание для v3-принтера»; evidence `helper-g3/missing-data.tsv`) | Read |
| The class markers `ROUNDTRIP_OK/PRINT_DIFFERS/NODES_DIFFER/REPARSE_REFUSED` otherwise occur in the repo only in the tool itself (two copies), the helper-g11 inventory and its writer, and the text-cycle section files of this request | grep `ROUNDTRIP_OK\|PRINT_DIFFERS\|NODES_DIFFER\|REPARSE_REFUSED` over `steps/`, `build2/`, `dev/pointer_forms/` (background run, completed: 7 hits — `steps/…/p0_roundtrip.py`, its `build2/coder-grammar-20261127/coder-tools-20261129/` copy, `helper-g11/ROUNDTRIP-INVENTORY.md` + `helper-g11/write_inventory.py`, `TEXT-CYCLE-INVENTORY.md`, this worker's `TEXT-CYCLE-C.md` + `probes/textcycle-c/roundtrip.tsv`) | grep |
| Exhaustive search: NO file named `roundtrip*` exists anywhere under `build2/` at any depth (the only case-insensitive hit is the helper-g11 `ROUNDTRIP-INVENTORY.md` itself); no `roundtrip.tsv`, no `print1/` receipts | `find build2 -name 'roundtrip*' -type f` (full-depth background run, completed, 0 hits) | find |
| The only `roundtrip.tsv` under `steps/` is a DIFFERENT instrument (columns `pass value seen data_sha256 graph_sha256` — the local-link graph probe), 4 lines | `steps/witnesses/opus-2912-local-link-20261203/roundtrip.tsv` | Read |
| The helper's own stage inventory records for the criterion item 5: «P0-расписки корпуса: 665 расписок широкого прогона 3 дек.» and, for the production `исходник → P0 → печать → P0` receipts, «записи нет» | `dev/pointer_forms/helper/p2911/GRAMMAR-STAGE-STATUS.md:28` | Read |
| The «665 расписок» are wide-set VERDICT receipts (362 of 665 matched the reference), not roundtrip receipts | `steps/witnesses/expression-grouping-20261203/README.md:126` | Read |
| Closest existing corpus receipt of the same-tree kind: `p0_same_tree.py` — the P0 trees of 4 769 files under five roots read by two Graph producers, word for word, 94 697 readings, 0 differences (29 Nov); same-tree, not round-trip | `steps/handoff/coder-20261129/coder-tools-20261129/p0_same_tree.py` (header), `steps/current.md:281–283` | Read |

Conclusion for C: the tool ran once on the corpus that mattered (472 cases, baseline of 28 Nov) and the recorded
result says what the smoke re-confirms on today's probe: PRINT_DIFFERS 11 and REPARSE_REFUSED 412 of 423 positive —
the parser's own tree print is not a re-readable source, so the `исходник → P0 → печать → P0` receipt never had a
single ROUNDTRIP_OK-class corpus pass to point at. The cited log file itself is gone from `build2` (only the
helper-g11 quotation survives); no newer corpus run of the tool exists anywhere in `steps/` or `build2/`. The
grammar-stage inventory's «записи нет» for the criterion holds in the sense that no live receipt exists — but the
28 Nov baseline quotation above is the recorded result the criterion's «частичный результат» refers to.

## D. The P0 «tree → text» print (`lm_p0_dump*`), its canonical formatting rules

# TEXT-CYCLE D — the P0 «tree → text» print (`lm_p0_dump*`), its canonical formatting rules

Helper (A/B/D worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan #source-roundtrip-after-parser-20261129 (:483–496); `projects/graph-input.md:45` (the P0 document
owns source, tree, diagnostics); `steps/tolmx-receivers-20261117.md` (the tree print as the builder's input
record). Companions: TEXT-CYCLE-A.md (graph printers), TEXT-CYCLE-B.md (tree keeps/lacks).

## Sources read (ACTIVE COPY)

| file | role | checked by |
|---|---|---|
| `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` | all `lm_p0_dump*` functions | shadow_check SHADOWED == tree-win == tree-linux (byte-equal, `cmp`) |
| `seed/linux/base/src/l1src/p0.h.lm1` | `LmP0Dump`, `LmP0DumpFrame`, the `LM_P0_DUMP_*` phases | shadow_check «from base»; `cmp` == `build2/opus-lw/stage-coder-ptrfix01/src/l1src/p0.h.lm1` |
| `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2` | the consumer (`p0` mode 0 prints the dump byte for byte; modes 1/2 re-render with tails) | SHADOWED == both trees |

Probes: `dev/pointer_forms/helper/p2911/probes/textcycle-ad/*.log` (binary
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`, `-- p0 FILE [flags|nodes]`).
Line numbers below are the ACTIVE copy of `p0_parser.lm2` (8812 lines); the file carries the original
`parser.lm1` line in a comment above each function.

## 1. The function inventory

| function | file:line | original | role |
|---|---|---|---|
| `lm_p0_node_kind_class_name` | `p0_parser.lm2:85–95` | — | the class names: `structure`, `frame`, `atom`, `disabled`, else `unknown` |
| `lm_p0_dump_append_size` | `:965–978` | parser.lm1:801 | decimal size into the buffer (reversed digits, `0` for zero) |
| `lm_p0_dump_append_field_count_line` | `:981–985` | parser.lm1:818 | ` fields=<N>\n` |
| `lm_p0_dump_reserve` | `:8493–8515` | parser.lm1:4521 | grow `LmP0Dump` (data/length/capacity/failed, `p0.h.lm1:403–408`) |
| `lm_p0_dump_append` / `lm_p0_dump_append_cstr` | `:8518–8529` | parser.lm1:4543/4551 | append bytes / NUL-terminated |
| `lm_p0_dump_indent` | `:8532–8539` | parser.lm1:4555 | **2 spaces per indent level** |
| `lm_p0_dump_text` | `:8542–8548` | parser.lm1:4564 | a text in double quotes, **raw bytes, no escaping** |
| `lm_p0_dump_frame_new` | `:8551–8559` | parser.lm1:4571 | a walk frame (`LmP0DumpFrame`, phase+indent, `p0.h.lm1:410–417`) |
| `lm_p0_dump_push_frame` / `push_node` / `push_structure` / `push_trailer` | `:8562–8607` | parser.lm1:4580–4611 | the explicit stack (`LM_P0_DUMP_NODE 1, STRUCTURE 2, TRAILER 3`, `p0.h.lm1:97–99`) |
| `lm_p0_dump_stack_new` / `stack_delete` | `:8610–8626` | parser.lm1:4621/4629 | the `LmOwnPtrStack` of the walk |
| `lm_p0_dump_run` | `:8629–8749` | parser.lm1:4637 | the walker — all the formatting lives here (§2) |
| `lm_p0_dump_node` | `:8752–8766` | parser.lm1:4736 | walk one node at an indent |
| `lm_p0_dump_new` / `take_data` / `delete` | `:8769–8791` | parser.lm1:4751–4766 | buffer lifecycle |
| `lm_p0_dump_alloc(document)` | `:8794–8812` | parser.lm1:4774 | the entry: an empty string for a document without a root; otherwise the whole tree as one owned NUL-terminated string; 0 when the walk failed |

## 2. The canonical formatting rules (all in `lm_p0_dump_run` unless noted)

| rule | file:line | checked by |
|---|---|---|
| **Order**: one line per node in field order; a Structure prints its line first, then its fields indented, then its trailer indented (pushed before the structure, so the trailer prints after the body) | `:8670–8675` (push order `:8673`) | probe `tc_ad_print-p0.log` (`Tail cutter trailer` after `Case`'s fields) |
| **Indent** = 2 spaces per level; the root at 0, its fields at 1 (the tool's renderer uses the same 2 spaces, `l2_graph_tool.lm2:409–415`) | `:8532–8539`, indent increments `:8673`, `:8684`, `:8693`, `:8743` | every p0 probe |
| **Prefix words before the class name**, in this order: `Inactive `, `MIX ` (and, for a string mark, `at <atom_char> `), `PositionalSkip `, `Square `, `Postfix ` — **no `SliceSeparator` word in the parser's own print** | `:8648–8669` | probe `tc_ad_print-p0flags.log`; the tool's renderer adds `SliceSeparator ` (`l2_graph_tool.lm2:439–440`) — a difference between the two prints |
| **Structure line**: `<prefix>structure fields=<N>` | `:8670–8672` | every probe |
| **Frame line**: `<prefix>frame head="<raw head bytes>" body=structure fields=<N>` — the head in quotes, raw; `body=structure` is the fixed class name, not a pointer | `:8677–8683` | probe `tc_ad_quoted-p0.log` (`head="data\`x`"`) |
| **Atom line**: `<prefix>atom "<raw atom bytes>"` — **no escaping**: a quote inside the text is printed as itself, so the output is unambiguous only because the reader knows the rule | `:8688–8692` (`lm_p0_dump_text` `:8542–8548`) | probe: atom `""""a""""b""""` for the written `"""a""""b"""` |
| **Disabled line**: `disabled "<raw text>"` (no marks structure) | `:8697–8701` | read |
| **Unknown kind**: `<class> kind=<number>` | `:8702–8706` | read |
| **Atom's string marks**: after the atom line, its `marks` Structure at indent+1 (one `MIX at N` line per mark, in the order of the text) | `:8693–8695` | read; the marks scanner `:2645` |
| **Trailer line**: `Tail cutter trailer spelling="<text>" fields=<N>` when `TAIL_CUTTER`, else `Trailer spelling="<text>" fields=<N>`; its body fields at indent+1. The trailer prints **only when it exists**; a 0 trailer prints nothing | `:8724–8746` (`:8733–8734`) | probe `tc_ad_print-p0.log` (`Tail cutter trailer spelling="end" fields=1`) |
| **Fields with a 0 value node are skipped silently** (`while field != 0 && field\value = 0: next`) — an empty slot leaves no trace | `:8711–8717` | read |
| **Empty document**: `lm_p0_dump_alloc` of a rootless document gives the empty string, not an error | `:8794–8802` | read |
| **Failure**: any push/allocation failure sets `dump\failed`, and `lm_p0_dump_alloc` answers 0 | `:8638–8640`, `:8761–8764`, `:8803–8806` | read |

## 3. What the print shows and what it hides

| fact | file:line | checked by |
|---|---|---|
| The ordinary print (tool mode 0) is this dump **byte for byte** («Without flags and nodes the print is the parser's own, byte for byte») | `l2_graph_tool.lm2:504–505`, `:543–546` | read + probe `tc_ad_print.log` |
| Hidden in every mode: comments, blank lines, `---`, the `,`/`;` byte, indent/dot numbers, trailer offsets — the tree has none of them (TEXT-CYCLE-B §3) | — | TEXT-CYCLE-B |
| The `flags` mode adds, after the text ` ##`, the node flags in `[]` and the Frame/trailer flags in `{}` — names from the three tables (`lm_graph_flag_name`); `nodes` adds the span `@offset+length line:column` before them; everything before ` ##` is the ordinary line — except the added `SliceSeparator ` prefix word | `l2_graph_tool.lm2:309–314`, `:318–369`, `:398–441` | probes `tc_ad_print-p0flags.log`, `tc_ad_print-p0nodes.log` |
| The P0 tree print is the builder's INPUT record: the builder reads the tree, not this text; the text is for the record of a slice and the parser suite | `l2_graph_tool.lm2:284–286` | norm (`projects/graph-input.md:45–47`) |

## 4. Roundtrip reading of this print

The print is **not** a language text and is not meant to re-read: it is the parser's own view (`head="…"`
quoted forms, `fields=N` counts, prefix words). The roundtrip «исходник → P0 → печать → P0» of the criterion
(:481) therefore cannot run through `lm_p0_dump*`; its receipt format is the `nodes`/`boundaries` views
(spans and boundary rows) plus structure comparison (`lm_graph_p0_same_*` in the tool, `:985–1140`), not a
re-parse of the dump. «Норма молчит» on a canonical text form of the P0 tree; the only canonical text of the
cycle is the graph print (TEXT-CYCLE-A), which is the `toLmx` stand-in.

## E. Вход «текст → чистый граф»: три записи, preflight, fromLmx в каталоге

# TEXT-CYCLE-E — вход «текст → чистый граф»: три записи, preflight, fromLmx в каталоге (CODER-HELPER-S5-TEXTCYCLE-20261204-S5)

helper, 4 декабря 2026. Только чтение и малые пробы (пробы — не сборки). Пробный инструмент — `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (поколение coder-ptrfix01; обёртка eternal-driver в нём валит программу R0 — «producer count is the translation-known number of qualified roots» — поэтому `exit=` в журналах проб принадлежит обёртке, а не команде; доказательства — строки stdout/stderr команды). Все цитируемые файлы действующих копий проверены `shadow_check.py` по tree-win и tree-linux — SAME (5 файлов: `l2_graph_build.lm2`, `l2_graph_tool.lm2`, `lmx_graph.lm2`, `l2_frontend_graph.lm2`, helper/s5 `lmx_graph_run.lm2`). Журналы проб: `dev/pointer_forms/helper/p2911/probes/textcycle/tc-*.log`.

## Э0. Норма (ожидания, не подгонка к прогонам)

| место | текст (кратно) |
| --- | --- |
| next_core_tasks_v3.md:483–496 (`#source-roundtrip-after-parser-20261129`) | Для каждого принимаемого исходника: чистый граф штатным парсером и построителем; `toLmx` выводит исходник с тем же смыслом; метки `{#MIX}` на этом этапе пропускаются и при сравнении исключаются; результат — в `fromLmx`, заново построенный чистый граф сравнивается с первым: узлы, порядок и роли полей, выражения и вложенность, типы, значения, имена, связи `parent`, тождество общих целей, комментарии; адреса выделения могут отличаться; позиции задаёт стандартное форматирование |
| next_core_tasks_v3.md:481 (п. 5) | Критерий перехода к ядру: производственные расписки `исходник → P0 → печать → P0`, совпадение структуры и диапазонов; расписки Python-моделей — частичный результат |
| docs/spec/LMX_semantics.ru.md:2676–2678 (`#from-lmx-contract`) | `sys\fromLmx(text)` строит чистый граф из текста LMX до трансляции; один вход — текст любого Message, включая файл исходников, и текст текущего графа от `sys\toLmx`; файл и текст из памяти проходят через общий P0 и построитель; имена связываются с каноническими строками принимающего процесса; интерпретатор проверяет достигнутое им, неисполненные ветви заранее не запускаются |
| docs/spec/LMX_semantics.ru.md:2667–2674 (`#source-codec`) | Обратная сторона цикла: `toLmx` выводит целиком текущий чистый граф; повторное чтение сохраняет полный смысл; форматирование может отличаться |
| docs/spec/kernel-implementation.ru.md:1121–1143 (`#codec`) | `sys\fromLmx` использует общий парсер и сборщик, канонические строки и восстановление связей; диагностический дамп, теряющий пустые элементы или безымянные циклы, не принимается за кодек лишь потому, что его текст читаем |
| projects/graph-input.md:39–43 («Существующие входы построителя») | Опись по `b77fa97cd`: `lm_p0_parse_bytes` — вход из памяти; `lm_graph_build_file` уже вызывает `lm_graph_build_root` и освобождает документ; `lm_graph_build_sources` — список файлов с картой позиций; каталог уже содержит `fromLmx(text)` с пустым `cSymbol` и статусом `IMPLEMENTATION_NOT_VERIFIED` (:41); сводить потребителей к одному построителю и передавать готовый корень (:44) |

## Э1. Три записи построителя

| факт | файл:строка | чем проверено |
| --- | --- | --- |
| Модуль построителя: экспорт стадии — `lm_graph_build_file`; «P0 tree -> clean graph (§1a)» | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:18, 138 | чтение; shadow_check SAME |
| `fn: lm_graph_build_file (c.LmxGraph@: g; const: (char@: path); c.Lmx@@: out) int` — берёт граф `g`, путь, выход `out`; возвращает 0 + корень, 1 без памяти, 2 когда файл не разбирается (диагностика напечатана) или неизвестный узел; `.lm2` → `level2 := 1`; вызывает `lm_p0_parse_file(path, @ doc)`, при отказе печатает `graph: PATH:LINE:COL: MSG` (или `cannot read or parse`), уничтожает документ | l2_graph_build.lm2:2343–2371 (сигнатура 2346; `.lm2` 2355–2356; разбор 2358; диагностика 2360–2365; построение 2368) | чтение кода |
| `fn: lm_graph_build_root (c.LmxGraph@: g; c.LmP0Document@: doc; int: level2; c.Lmx@@: out) int` — берёт граф, ДОКУМЕНТ P0 (не байты), признак L2, выход; отказ 2 при `g/out/nd = 0` или корень не `LM_P0_NODE_STRUCTURE`; `level2 = 0`: корень `lmx_graph_lmx(g, 0, n)` с `n = lm_graph_count_active(s)`, поля строит по одному (`lm_graph_build_field`); `level2 = 1`: корень из ОДНОГО слота, поля файла собираются в запись `L2` (`lm_graph_build_fields` + `lmx_graph_name_address(g, record, state\w_l2)`), запись кладётся в слот 0; в конце `lmx_graph_construct(g, root)` и корень в `out` | l2_graph_build.lm2:2297–2341 (отказ 2307–2308; ветка level2 2312–2324; поля 2328–2333; construct 2336) | чтение кода |
| Активные поля: `lm_graph_active` пропускает узлы `LM_P0_NODE_DISABLED` и узлы с флагами `INACTIVE \| MIX` — Mix-материал в чистый граф не входит | l2_graph_build.lm2:80–105 | чтение кода; виды узлов P0: seed/headers/l1src/p0.lm1.h:8–11 (STRUCTURE 1, FRAME 2, ATOM 3, DISABLED 4; флаги 14–17) |
| `fn: lm_graph_build_sources (c.LmxGraph@: g; const: (char@: paths); c.Lmx@@: out) int` — берёт ОДИН путь или несколько через `;`; одиночный путь → `lm_graph_build_file` (58); несколько: тексты читаются (`lm_graph_groups_read`), склеиваются в ОДИН текст, каждый источник кончается пустой строкой, разбирается одним `lm_p0_parse_bytes`; диагностика парсера отображается назад в свой источник картой первых строк `firsts[]` (133–137: `PATH:LINE:COLUMN` с пересчётом строки); уровни вперемешку (`.lm2` и прочие) — отказ 2 (99–101); в конце `lm_graph_build_root(g, doc, level2, out)` (142) и освобождение | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:32–150 (сигнатура 36; одиночный 57–58; склейка 107–127; разбор 128; отображение 133–137; построение 142) | чтение кода |
| Ничего не исполняется: комментарий входа «Nothing is executed» | l2_graph_tool.lm2:34 | чтение |

## Э2. Интеграция preflight

| факт | файл:строка | чем проверено |
| --- | --- | --- |
| ДЕЙСТВУЮЩАЯ копия (sonnet/s5): `lm_graph_build_root` вызывает ТОЛЬКО `lmx_graph_construct`; вызова `lmx_graph_preflight` после построения НЕТ | l2_graph_build.lm2:2335–2338; grep «preflight» по файлу — совпадений нет | чтение; grep |
| Отслеживаемое поколение (selfbuild, HEAD): построитель ЕЩЁ вызывает construct + preflight: `r := c.lmx_graph_construct(g, root); … r := c.lmx_graph_preflight(g, root)` | selfbuild/src/l2src/l2_graph_build.lm2:1634–1636 | чтение |
| `fn: lmx_graph_preflight (c.LmxGraph@: g; c.Lmx@: root) int` в ядре s5 жив: «явный preflight выбирает корневой вызов и доходит лишь до его известных вызываемых» = `lmx_graph_space_open` + `lmx_graph_compile_levels(g, 0, lmx_graph_file_code(g, root), 0, 0)`; в дереве s5 У НЕГО НЕТ ВЫЗЫВАЮЩЕГО (осталось только имя в списке экспортов) | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:8602–8612; экспорт: dev/pointer_forms/sonnet/s5/tools/build.lm2:2731; grep вызывающих по sonnet/s5 и helper/s5 — пусто | чтение; grep |
| Выбор сместился к потребителям: `run FILE ENTRY` — `lmx_graph_compile_levels(g, parent, scope, 0, 0)` затем `lmx_graph_call_data` | l2_graph_tool.lm2:209–210 | чтение |
| `emit`: `lm_graph_emit_entry_levels` — `lmx_graph_compile_levels` по entry (3116 без entry, 3133 с методами) | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2:3112–3133 | чтение |
| Команда `check FILE` = `lm_graph_run_file(args[2], 0, 0)` — «Build/preflight only … no activation or executor is entered»: построение + два дампа, без исполнения (слово «preflight» в комментарии — остаток прежней схемы, где preflight звался из построителя) | l2_graph_tool.lm2:2187–2189 | чтение; проба `check` (Э4) |
| Hosted frontend: `lm_compiler_graph_translate` строит граф юнита `lm_graph_build_file` (1496), снимает запись `L2` через `lmx_graph_file_code` (1506), открывает namespace обхода, переводит; арена своя | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2:1477–1540 (сигнатура 1480; построение 1496; file_code 1506) | чтение |
| Дно построения: `lmx_graph_construct` (ядро) — «явное новое построение графа, никогда чтение/backfill существующего DATA; свой свежий namespace умирает здесь; retained F — обычное содержимое графа; позднейший preflight или исполнение создаёт свой независимый F» | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:8405–8411 (комментарий 8405–8409, сигнатура 8411) | чтение |
| Опись graph-input.md (:42) про construct→preflight→корень соответствует ПОКОЛЕНИЮ b77fa97cd/selfbuild, не действующей копии s5 — расхождение записать в AUDIT приёмки шага 1 | projects/graph-input.md:42 против l2_graph_build.lm2:2335–2338 | сопоставление двух копий |

## Э3. `fromLmx` в каталоге: статус IMPLEMENTATION_NOT_VERIFIED

| факт | файл:строка | чем проверено |
| --- | --- | --- |
| Запись каталога entry0014: `name "fromLmx"`, `package "sys"`, `target "sys\fromLmx"`, `signature "fromLmx(text)"`, `source "docs/spec/LMX_semantics.en.md"`, `sourceLine 203`, `status "NORMATIVE_SYSTEM_CONTRACT; IMPLEMENTATION_NOT_VERIFIED"`, `cSymbol ""`, `executed 0` | docs/core_catalog/core/system_receivers.lmx:134–143 | чтение |
| Соседние записи того же статуса `NORMATIVE_SYSTEM_CONTRACT; IMPLEMENTATION_NOT_VERIFIED` (у всех `executed 0`, у машинных — пустой `cSymbol`): check (entry0001 :4–13), checkL3 (entry0002 :14–23), translate (entry0003 :24–33), compile (entry0004 :34–43), `toLmx` (entry0013 :124–133), typeof (entry0012 :114–123), assert (entry0015 :144–153), indexof (entry0016 :154–163) — весь блок ресиверов | system_receivers.lmx:4–163 | чтение |
| sourceLine 203 — строка перечня `sys\`-операций в EN-спецификации (`sys\toLmx`, `sys\fromLmx` в списке) | docs/spec/LMX_semantics.en.md:200–206 (перечень 203); RU: docs/spec/LMX_semantics.ru.md:187 | чтение |
| Формы языка упоминают группу: «`sys\check/checkL3/translate/compile/toLmx/fromLmx`» | docs/core_catalog/core/language_forms.lmx:173 | чтение |
| Индекс lmx-dev — строки-указатели (не реализация): `plan.from_lmx` → план `#from-lmx-after-grammar-20261127`; `graph.from_lmx` → `docs/spec/LMX_semantics.ru.md#from-lmx-contract` | tools/lmx_dev/catalogue.json:106–107 | чтение |
| Статус продублирован: projects/graph-input.md:41 («уже содержит `fromLmx(text)` с пустым `cSymbol` и статусом `IMPLEMENTATION_NOT_VERIFIED`»); опись helper — этап «НЕ НАЧАТО (записи нет)», «toLmx не реализован» | projects/graph-input.md:41; dev/pointer_forms/helper/p2911/GRAMMAR-STAGE-STATUS.md:29 | чтение |
| Что ЕСТЬ: путь «текст/файл → P0 → чистый граф» как машинные входы построителя (Э1), общий конструктор ядра `lmx_graph_construct` и интернированные написания (lmx_graph.lm2:7–26, 317), диагностическая печать графа | Э1; dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:2–5, 317 | чтение кода |
| Чего НЕТ: самой привязки `sys\fromLmx` — поля группы `sys` в обычной программе, входа из ПАМЯТИ как ресивера (`executed 0`, `cSymbol ""`); обратной печати `toLmx` тоже нет — в ядре только «toLmx-like print (§8)» для наблюдений (`lmx_graph_dump*`); шаг 4 развёртывания (Message/полный кодек) открыт | system_receivers.lmx:142–143; dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:5055, 5985–6032; projects/graph-input.md:66–72 (шаги 1–4) | чтение; grep «fromLmx» по src s5 — только комментарий lmx_graph.lm2:3 |
| Ядро спроектировано как сторона fromLmx: «общий низкоуровневый конструктор графа, которым одинаково пользуются построитель, сгенерированная инициализация выпущенного юнита и fromLmx (§1a)» | lmx_graph.lm2:2–5 | чтение |
| ПРОБА: командного слова `fromLmx`/`toLmx` у graph_trans нет — отказ-usage перечисляет только `check \| run \| emit \| emit-check \| p0 \| retype \| groups \| intern` | проба `graph_trans-prod.exe -- fromLmx FILE` → usage (probes/textcycle/tc-usage.log); тот же список в коде: l2_graph_tool.lm2:2239 (usage-строка) | прогон-проба |

## Э4. Пробы (журналы в probes/textcycle/)

| проба | команда | наблюдение | чем проверено |
| --- | --- | --- | --- |
| tc-min.lmx (`int: a 2 / int: b 3 / int: s 0 / s := a + b`) строится и печатается | `-- check tc_min.lmx` | GRAPH-BEFORE-BEGIN … `int: a 2 / int: b 3 / int: s 0 / :=: s (a + b)` … END | tc-check-whole.log |
| тот же файл в чтении частями (chunk) | `-- check tc_min.lmx parts chunk` | `GRAPH-PARTS parts 1 need-more 1 readings 1 equal 1` | tc-check-parts-chunk.log |
| разрез внутри токена (offset 3) | `-- check tc_min.lmx parts offsets:3` | `GRAPH-PARTS parts 2 need-more 2 readings 1 equal 1` — чтение с продолжением дало тот же дамп | tc-check-parts-offsets3.log |
| `fromLmx` как команда | `-- fromLmx tc_one.lmx` | usage-отказ (нет такого слова) | tc-usage.log |

## Итог E

Вход «текст → граф» существует как три машинные записи: `lm_graph_build_file` (s5 l2_graph_build.lm2:2346, файл → P0 → корень), `lm_graph_build_root` (:2297, документ P0 → корень, `.lm2` заворачивается в запись `L2`, в конце `lmx_graph_construct`) и `lm_graph_build_sources` (s5 l2_graph_tool.lm2:36, список путей через `;` — один склеенный текст, карта позиций, «nothing is executed»). Интеграция preflight в поколении s5 ИЗМЕНИЛАСЬ против отслеживаемого selfbuild: построитель зовёт только `lmx_graph_construct` (:2336), `lmx_graph_preflight` (helper/s5 lmx_graph_run.lm2:8603) вызывающих в дереве s5 не имеет, выбор перенесён к потребителям (`compile_levels` в run :209, emit :3116/:3133, frontend через `lm_compiler_graph_translate` :1496). `fromLmx` в каталоге — только нормативная запись: entry0014 (system_receivers.lmx:134–143) со статусом `NORMATIVE_SYSTEM_CONTRACT; IMPLEMENTATION_NOT_VERIFIED`, `cSymbol ""`, `executed 0`; реализация как `sys`-ресивера отсутствует, командного слова нет (проба), `toLmx` не реализован (печать §8 — диагностический дамп, не кодек). Шаг 1 развёртывания («Файл и память») по graph-input.md:66 открыт, и опись :42 (construct→preflight) описывает прежнее поколение.

## F. Сравнение двух чистых графов: существует ли инструмент, ближайшее сегодня, минимальный читатель

# TEXT-CYCLE-F — сравнение двух чистых графов: существует ли инструмент, ближайшее сегодня, минимальный читатель (CODER-HELPER-S5-TEXTCYCLE-20261204-S5)

helper, 4 декабря 2026. Только чтение и малые пробы (пробы — не сборки). Пробный инструмент — `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (поколение coder-ptrfix01; обёртка eternal-driver в нём валит программу R0, поэтому `exit=` в журналах — ответ обёртки, доказательства — строки stdout команды). Цитируемые файлы действующих копий (sonnet/s5 `l2_graph_tool.lm2`, `l2_graph_emit.lm2`, `lmx_graph.lm2`, `l2_graph_build.lm2`; helper/s5 `lmx_graph_run.lm2`) проверены `shadow_check.py` по tree-win и tree-linux — SAME. Журналы проб: `dev/pointer_forms/helper/p2911/probes/textcycle/tc-*.log`.

## Ф0. Норма (что обязано совпасть)

| место | текст (кратно) |
| --- | --- |
| next_core_tasks_v3.md:489–493 | Заново построенный чистый график сравнивается с первым: совпасть должны узлы, порядок и роли полей, выражения и их вложенность, типы, значения, имена, связи `parent`, тождество общих целей и комментарии; адреса выделения могут отличаться; позиции в тексте определяются стандартным форматированием |
| next_core_tasks_v3.md:487–489 | Метки `{#MIX}` при сравнении исходников и графов ИСКЛЮЧАЮТСЯ (на этом этапе) |
| projects/graph-input.md:32 (проверка 9) | Круговой проход: после `fromLmx(toLmx(S))` сверить длины и байты, порядок вхождений, отсутствие имени и тождество общей цели; два ссылки на одну цель |
| docs/spec/kernel-implementation.ru.md:1142–1143 | Диагностический дамп, теряющий пустые элементы или безымянные циклы, не принимается за кодек лишь потому, что его текст читаем |

## Ф1. Вердикт: прямого инструмента сравнения двух графов НЕТ

| факт | файл:строка | чем проверено |
| --- | --- | --- |
| Ни одна функция `l2_graph_tool.lm2` не берёт два корня/два графа и не отвечает «равны/не равны»: все совпадения «compare/equal» — из кода `check parts` (сравнение РАЗБОРОВ документа whole vs частями) и словарных слов | grep «compare\|equal\|identical\|same graph» по l2_graph_tool.lm2 → только :1098–1661 (P0 same-reading), :1747–1935 (GRAPH-PARTS) | grep; чтение |
| В ядре `lmx_graph.lm2` нет входа «граф против графа»: перечень `fn:` — доступ к ОДНОМУ графу (kind/count/get/name/leaf/pointer) и семья печати `lmx_graph_dump*` | grep «^fn: » по lmx_graph.lm2:56–6032; семья печати 3134–6032 | grep; чтение |
| В исполнителе `lmx_graph_run.lm2` сравнений двух графов тоже нет (preflight-хелперы — по одному имени места) | grep «preflight» по lmx_graph_run.lm2 → 6999–7098 (written/places/target/scope_of), 8603 (корневой) | grep |
| Сравнительные инструменты кодера лежат ВЫШЕ графа: вердикты прогонов и деревья P0, не чистые графы | dev/pointer_forms/coder/p2911/compare_wide.py:1–8 (вердикты REGRESSED/REPAIRED/CHANGED/MOVED), verdict_join.py:1–8 (`exit N \| interp=.. \| interp:hash`), tree_function.py:1–6 (дамбы `-- p0` по именам верхнего уровня), tree_vs_worktree.py:1–6 (файлы дерева, не графы) | чтение заголовков |

## Ф2. Ближайшее сегодня

| факт | файл:строка | чем проверено |
| --- | --- | --- |
| Каноническая печать графа: `lmx_graph_dump` → `lmx_graph_dump_by_level` (:5987, «the toLmx-like text of the fields of lmx … checked, or unchecked as native L2 compiles it (the checks by level)») | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:5985–6010 (dump 6007) | чтение |
| Помеченная печать `GRAPH-<mark>-BEGIN/END`: «what a check reads from a run's log» — `lmx_graph_dump_marked` / `_unchecked` | lmx_graph.lm2:6011–6031 | чтение |
| Печать в строку: `lm_graph_dump_text(g, root)` — malloc-текст помеченного дампа «BEFORE» через scratch-файл | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2:3393–3404 | чтение |
| ЕДИНСТВЕННЫЙ рабочий аналог сравнения: `lm_graph_check_parts_file` — один и тот же файл строится ДВАЖДЫ в РАЗНЫХ аренах (whole и возобновлённые чтения), каждый корень печатается `lm_graph_dump_text`, печатии сравниваются `strcmp` ПОСЛОВНО; зачёт `equal = readings`; отказ обоих сторон приравнивается по ответу и диагностике разбора; строка `GRAPH-PARTS parts N need-more M readings R equal E`, выход 0 при полном равенстве | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:1738–1935 (комментарий схемы 1738–1755; сборка одной стороны `lm_graph_check_parts_build` 1757–1784; strcmp 1887; строка 1916; выход 1917–1920) | чтение кода; пробы Ф4 |
| ОГРАНИЧЕНИЕ аналога: он сравнивает печатный ТЕКСТ двух графов ОДНОГО построителя из одних байтов; два графа никогда не держатся в одном процессе; адреса в печать не входят, поэтому «тождество общих целей» видно лишь повтором написанного имени, не идентичностью адресов; комментарии печать не выводит (Ф3 п. 10) | l2_graph_tool.lm2:1887 (strcmp текстов) против нормы :492 (адреса могут отличаться, цели — по тождеству) | сопоставление с нормой |
| GRAPH-BEFORE / GRAPH-AFTER: `lm_graph_run_file` печатает граф до и после исполнения ядра — сравнение делает ВНЕШНИЙ читатель лога (байт-в-байт), в коде сравнения нет | l2_graph_tool.lm2:220–258 (сигнатура 221, BEFORE 235, AFTER 252) | чтение |
| `emit-check`: корневой хук печатает BEFORE/AFTER вокруг каждого прогона в порождённой программе (`lm_graph_check_root`) | l2_graph_emit.lm2:3263–3272 | чтение |
| Циклы в печати срезаются путём печати M11 (повторная Structure печатается именем, не разворачивается) — печать НЕ теряет цикл, но и не показывает его адрес | lmx_graph.lm2:5061–5080 (комментарий пути 5061–5069, dump_enter 5071, dump_on_path 5080) | чтение |
| Пустые позиции и безымянные циклы — требование #codec к кодеку: дамп, который их теряет, кодеком не считается; у нынешней печати пустые позиции и безымянные поля печатаются, но проверка этого — вручную, тестом не закреплена | docs/spec/kernel-implementation.ru.md:1142–1143; печать полей lmx_graph.lm2:5479 (`lmx_graph_dump_fields`) | сопоставление |

## Ф3. Минимальный читатель: поля записи, которые должен читать сравнитель (перечень по доступам `lmx_graph.lm2`, s5 — SAME)

| # | что читать | доступ (файл:строка) | замечание для сравнения |
| --- | --- | --- | --- |
| 1 | Тождество узла | сам адрес; счёт и слоты: `lmx_graph_count` lmx_graph.lm2:632–640, `lmx_graph_get` :641–649, `lmx_graph_get_in` :660–666, размещение `lmx_graph_lmx` :581–598 | внутри ОДНОГО графа тождество цели = равенство адресов; МЕЖДУ графами адреса не сравниваются (норма :493) |
| 2 | Вид узла | `lmx_graph_kind` :815–824; вид по ссылке `lmx_graph_target_kind` :419–435; класс записи TypeRef `lmx_graph_record_class` :619–630 (computed/declaration/square); ссылка/указатель `lmx_graph_reference_kind` :2211, `lmx_graph_pointer_class` :2182 | LmxKind: примитив/массив/дети/Lmx (seed/headers/l2src/lmx.lm1.h:80–92) |
| 3 | Порядок и состав полей | слоты 1 (count/get); граница полей `lmx_graph_separator_after` :667–670 (бит LMX_SOURCE_SEPARATOR_PORT слота) | «порядок и роли полей» + границы групп |
| 4 | Роли полей / имена | `lmx_graph_slot_name` :1082–1100, `lmx_graph_name_of` :1059–1071, сверка канона `lmx_graph_name_address` :1034–1057, поиск по имени `lmx_graph_named` :1102–1122; байты написания `lmx_graph_word_text` :392–401; интерн `lmx_graph_intern_find` :56–66, `lmx_graph_intern` :317 | имя — канонический адрес написания (:17–18); МЕЖДУ графами сравнивать БАЙТЫ (у каждого своя копия интерна), внутри одного — адреса |
| 5 | Связь `parent` | поле заголовка Lmx `parent` — прямой read (`scope\parent`, напр. l2_graph_emit.lm2:3131); заголовок: `struct Lmx { Lmx * parent; VoidArray array; }` seed/headers/l2src/lmx.lm1.h:99–102 | доступа-функции нет — сравнитель читает поле сам |
| 6 | Терминальные листья (тип + значение + отсутствие) | запись листа `lmx_graph_leaf_record` :2220–2239 / `_in` :2240, вид листа `lmx_graph_leaf_kind` :1775, отсутствие `lmx_graph_leaf_absent` :1819, канонизация описания `lmx_graph_leaf_canonical` :1824, типизованное значение `lmx_graph_leaf_walk_value` :2492, описание значения `lmx_graph_value_description_in` :2574, тип связи `lmx_graph_link_type` :1782 | «типы, значения»: литерал и ABI скаляра — `LmxScalarLiteral`/`LmxScalarABI` (seed/headers/l2src/lmx.lm1.h:112–133); ядро читает их через `lmx_graph_scalar_type` (lmx_graph.lm2:1208) и `lmx_graph_scalar_binding` (:1264); сравнивать по каноническому описанию, не по адресу |
| 7 | Общие цели (ссылки, указатели) | `lmx_graph_ref_of` :462, `lmx_graph_ref_int` :453, разыменование `lmx_graph_deref_target` :511–536, чтение указателя `lmx_graph_pointer_read` :2069–2088, nil `lmx_graph_is_nil` :2166 | «тождество общих целей»: две ссылки на один объект = один адрес цели внутри графа |
| 8 | Слова-коды и выражения | код-атом — int-ячейка (`lmx_graph_target_kind` 1, :419); слово — ячейка WORD с каноническим адресом (:19–20); строки кода `lmx_graph_code_row` :2538 | головы/операторы сравниваются по адресам написаний (:25) |
| 9 | Оболочка файла | `lmx_graph_file_code` :6123 — корень файла против записи `L2` внутри него | сравнивать содержимое записи, не сам корень-файл |
| 10 | Комментарии | НЕТ доступа — носителя в чистом графе нет: grep «comment» по lmx_graph.lm2 / l2_graph_build.lm2 пуст; P0 хранит комментарии как trivia (виды узлов только STRUCTURE/FRAME/ATOM/DISABLED, seed/headers/l1src/p0.lm1.h:8–11), построитель берёт только активные узлы (l2_graph_build.lm2:80–88) | норма :491–492 ТРЕБУЕТ совпадения комментариев — «норма молчит» о носителе, а носителя нет: ось комментариев сегодня нечитаема; сравнитель либо ждёт носитель в графе, либо работает вне графа (по исходнику) |
| 11 | Метки `{#MIX}` | исключены нормой (:487–489) и построителем (`LM_P0_NODE_MIX` пропускается, l2_graph_build.lm2:85) | в сравнение не входят |

## Ф4. Пробы (журналы в probes/textcycle/)

| проба | команда | наблюдение | чем проверено |
| --- | --- | --- | --- |
| Побайтовое сравнение двух построений (whole vs chunk) | `-- check tc_min.lmx parts chunk` | `GRAPH-PARTS parts 1 need-more 1 readings 1 equal 1` | tc-check-parts-chunk.log |
| Разрез внутри токена | `-- check tc_min.lmx parts offsets:3` | `GRAPH-PARTS parts 2 need-more 2 readings 1 equal 1` | tc-check-parts-offsets3.log |
| Печать графа как таковая | `-- check tc_min.lmx` | GRAPH-BEFORE/`int: a 2`…`:=: s (a + b)`/END — канонический текст, адресов не содержит | tc-check-whole.log |

## Итог F

Инструмента «два чистых графа → равно/не равно» по осям нормы (узлы, порядок, роли полей, parent, общие цели, комментарии) СЕГОДНЯ НЕТ — ни в `l2_graph_tool.lm2`, ни в ядре (`lmx_graph.lm2`, `lmx_graph_run.lm2`); сравнительные средства кодера сидят выше (вердикты прогонов `compare_wide.py`/`verdict_join.py`, деревья P0 `tree_function.py`). Ближайший рабочий аналог — каноническая печать, сравненная байт-в-байт: `lm_graph_check_parts_file` строит файл дважды в разных аренах и сравнивает `lm_graph_dump_text` через `strcmp` (l2_graph_tool.lm2:1887, зачёт :1916–1920); вторая форма — GRAPH-BEFORE/AFTER (`lmx_graph_dump_marked`, lmx_graph.lm2:6023) с внешней сверкой лога; пробы подтверждают обе (`readings 1 equal 1`, в том числе с разрезом внутри токена). Ограничение аналога: печатный текст не несёт адресов, поэтому тождество общих целей им не устанавливается, а комментарии в графе не живут вовсе (носителя нет — ось нормы :491–492 нечитаема). Минимальному сравнителю двух графов достаточно перечня Ф3: заголовок Lmx (`parent`, count, слоты-адреса), вид узла и класс записи, разделитель слота, имена по каноническим написаниям (между графами — по байтам интерна), лист-записи (описание+значение+отсутствие), ссылки/указатели по адресам целей внутри своего графа, оболочка `L2` через `lmx_graph_file_code` — все поля закрыты доступами `lmx_graph.lm2` (:581–667, :815, :1034–1122, :1775–2492, :2538, :6123) плюс прямым чтением `parent`.

## G. The size of the «актуальный синтаксический корпус»

# TEXT-CYCLE G — the size of the «актуальный синтаксический корпус»

Helper (C/G/H worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan `next_core_tasks_v3.md` #source-roundtrip-after-parser-20261129 (:483–501) — «для всего актуального
синтаксического корпуса» (:481). All counts taken on the working tree at HEAD 6b13169a2+ (4 Dec 2026), `bash` `find`/`ls`
+ `python -I`; every command is reproducible as written. All paths absolute-rooted at `C:\Nyasha_Planet\LMX\`.

## 1. The table of counts

| # | set | count | counting command |
|---|---|---|---|
| 1 | parser-suite sources: `tests/parser/current/**.lmx` (incl. 5 subdirs: `call_data_revision`, `data_frames`, `dynamic_binding`, `imported_revision_2026-12-01`, `prefix_revision_2026-12-01`) | **723** | `find tests/parser/current -name '*.lmx' \| wc -l` |
| 2 | parser-suite expectations: rows in `tests/parser/current/expectations.json` | **556 rows / 499 distinct input paths** | `python -I -c "import json;d=json.load(open('tests/parser/current/expectations.json',encoding='utf-8'));print(len(d),len(set(r['path'] for r in d)))"` |
| 3 | — of which exit 0 (accepted) / exit 1 (refusal) | **447 / 109** | same, `Counter(r['exit'])` |
| 4 | — coverage: `.lmx` covered by ≥1 expectation path / not covered / expectation paths with no file under `current` | **493 / 230 / 6** (the 6 = the 5 explicitly chosen `imported` inputs of the README + 1 stale path) | walk `current` for `.lmx`, set-intersect with the expectation paths |
| 5 | graph fixture set (the checkout's only graph dir): `selfbuild/tests/graph` | **806 `.lm3` + 737 `.expected` + 14 `.lm2`** (1557 files) | `ls selfbuild/tests/graph/*.lm3 \| wc -l` (и `.expected`, `.lm2`) |
| 6 | dynamic set: `selfbuild/tests/dyn` | **205 `.lm2`** (all files) | `ls selfbuild/tests/dyn/*.lm2 \| wc -l` |
| 7 | leaf-writer test dirs: `dev/leaf_writer/haiku/l1_3/tests` / `dev/leaf_writer/sonnet/l1_3/tests` / `dev/leaf_writer/opus/l1/tree1c/tests` / `dev/leaf_writer/helper/l1_3` | **13 `.lm2` / 2 `.lm2` / 6 `.lm2` + 1 `.tsv` / no `tests` dir** | `find <dir> -type f \| wc -l` per dir |
| 8 | s5 stages' own tests (`<stage>/tests/graph`, the default fixtures of `lw_graph_part.sh`): stage-`a4e`, stage-`coder-ptrfix01` (newest) and stage-`seed-e1-20261204` | **806 `.lm3` + 737 `.expected` + 14 `.lm2`** in each — counts equal to row 5 (bytes NOT compared here; the recorded byte-level case: linux-s5-07 read the checkout's set — 96 programs and 2 expectations were other texts, the 101 verdict differences against `seed-e1-20261204` were all theirs) | `ls build2/opus-lw/stage-a4e/tests/graph/*.lm3 \| wc -l` (и `coder-ptrfix01`, `seed-e1-20261204`); `dev/leaf_writer/opus/l1/run_lw_parts.sh:29–34` — Read |
| 9 | s5 stage `tests/dyn` (stage-`coder-ptrfix01`) vs checkout | **206** vs **205** files — one file more in the stage; which one not inspected | `find build2/opus-lw/stage-coder-ptrfix01/tests/dyn -type f \| wc -l` |
| 10 | stage dirs holding `tests/graph` under `build2/opus-lw` | **219** | `ls -d build2/opus-lw/stage-*/tests/graph \| wc -l` |
| 11 | the wide set (the «665 programs» of the wide checks): `dev/acceptance/a4-wide/graph-full-{1..4}.tsv` | **167+166+166+166 = 665 rows** (+1 header each) | `for p in 1 2 3 4; do echo $(( $(wc -l < dev/acceptance/a4-wide/graph-full-$p.tsv) - 1 )); done` |
| 12 | — the wide-set runner reads `$S/tests/graph/NAME.lm3` (fallback `.lm2`) + `.expected` per row | runner selection | `dev/acceptance/a4-wide/rows_set.py:143–147` |
| 13 | `tests/doc_examples` | **1160 files = 18 `.lmx` + 1113 `.lm3`** + 20 json + 5 tsv + 2 py + 1 pyc + 1 md | `find tests/doc_examples -type f \| wc -l`; ext split by `sed 's/.*\.//' \| sort \| uniq -c` |
| 14 | `docs/spec/examples` | **226 files = 1 `.lmx` + 183 `.lm3`** + 18 md + 14 tsv + 7 json + 3 py | as row 13 |
| 15 | `docs/spec/patterns` | **1943 files = 134 `.lmx` + 337 `.lm3`** + 570 md + 277 json + 119 py + 82 png + 56 go + 49 cs + 44 hs + 41 java + 35 lisp + 33 jl + … (many-language pattern corpus) | as row 13 |
| 16 | adjacent parser dirs outside `current` (for completeness, not the `current` criterion): `tests/parser/imported` / `tests/parser/history` / `tests/parser/previous-l1` / `tests/catch_groups` / `tests/spec_revision_examples` / `tests/draft_examples` | **470 files (148 `.lmx`)** / **2** / **13** / **11 files (2 `.lmx`)** / **63 files (49 `.lm3`)** / **12 files (7 `.lmx` + 1 `.lm3`)** | `find <dir> -type f \| wc -l` per dir |
| 17 | the suite's own declared size (as of 2 Dec): «`current/expectations.json` содержит 531 прежних точных ожиданий» (`:4`); «531 запись относится к 474 различным входным файлам (469 current и пять явно выбранных imported-входов)» (`:18`) | stale vs rows 2–4 (556/499 today; `expectations.json` is modified in the working tree per `git status`) | `tests/parser/README.ru.md:4`, `:18` — Read |

## 2. Notes

| факт | файл:строка/путь | чем проверено |
|---|---|---|
| A top-level `tests/graph` does NOT exist; the graph fixture set of the checkout is `selfbuild/tests/graph`, and of a build stage `<stage>/tests/graph` (the default `FIXTURES`), the checkout's set being the exported fallback | `dev/leaf_writer/opus/l1/lw_graph_part.sh:29–32` | Read |
| The stage fixture rule: «the texts the stage was built with. A stage built from the seed holds only the old tests» | `dev/leaf_writer/opus/l1/run_lw_parts.sh:29–33` (head comment), `lw_graph_part.sh:29–32` | Read |
| The wide set is the graph SET of verdicts (run of `$S/tests/graph` in four parts), not the parser-suite and not a roundtrip receipt | `dev/acceptance/a4-wide/graph_set.sh:1–4` (head comment), `:27–29` | Read |
| Computed total of LMX-parseable candidate sources across rows 1, 5, 6, 7, 13, 14, 15, 16 (`.lmx`+`.lm3`+`.lm2`): 723 + 820 + 205 + 21 + 1131 + 184 + 471 + 207 ≈ **3 762** files (the 207 = imported 148 `.lmx` + catch_groups 2 `.lmx` + spec_revision 49 `.lm3` + draft 7 `.lmx` + 1 `.lm3`; `history`/`previous-l1` hold no parseable sources) — MY arithmetic over the rows above, NOT a recorded registry; the norm's «актуальный синтаксический корпус» has no canonical list file in the checkout («норма молчит» about its enumeration; the closest things are the expectations.json paths and the stage's `tests/graph` set) | — | computed from rows 1–16 |

## 3. Reading for the criterion

- The parser-suite (723 sources / 556 expectations) and the graph fixture set (806 `.lm3`) are the two largest fixed
  sets; the doc corpora (`doc_examples`, `spec/examples`, `spec/patterns`) add ~1.8 thousand `.lm3`/`.lmx` files with
  no expectation files.
- The stage's own `tests/graph` (row 8) is what an s5 acceptance actually reads; the checkout's copy can lag it in
  bytes while matching in count (`run_lw_parts.sh` head comment; linux-s5-07 case).
- Row 4 says 230 of the 723 parser sources carry no expectation row — a roundtrip receipt over «весь корпус» would
  cover them for the first time.

## H. What the kernel codec requires beyond the grammar's text cycle

# TEXT-CYCLE H — what the kernel codec requires beyond the grammar's text cycle

Helper (C/G/H worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: `docs/spec/kernel-implementation.ru.md` #codec (§8 «Сериализация и восстановление графа», :1121–1143) plus its
acceptance rows (:1218, :1227); complementary `docs/spec/LMX_semantics.ru.md` #source-codec (:2667–2675) and
#from-lmx-contract (:2676–2680). Purpose: separate «the grammar's text cycle» (plan
#source-roundtrip-after-parser-20261129, :483–501) from «the kernel state codec» — what §8 demands that the grammar
stage does not and cannot check.

## 1. The grammar's text cycle covers (for contrast; NOT re-enumerated below)

One process, sources → the production parser, Expression parser and common builder → `toLmx` prints a source of the
same meaning with standard formatting (skipping `{#MIX}`) → `fromLmx` rebuilds → compare nodes, field order and roles,
expressions and nesting, types, values, names, `parent` links, shared-target identity, comments; allocation addresses
may differ; positions per standard formatting (plan :483–496). The criterion adds: source ranges at the first parse
and separator return positions (plan :481), consumer trees of the common grouper, and the negative Expression cases.

## 2. The kernel §8 requirement lines BEYOND that cycle

| # | requirement | file:line |
|---|---|---|
| H1 | `sys\toLmx(@S)` saves the CURRENT graph of S: field order, EMPTY elements, shared links, CYCLES, names, parent links, typed content and absence, written receivers and written groups | kernel-implementation.ru.md:1124–1125 |
| H2 | a terminal primitive record serializes as its ordinary declaration | :1126 |
| H3 | computed receiver results are NOT silently substituted for the written record; the earlier source is not restored after explicit graph mutations; a receiver path is not a request to execute it before saving | :1126–1128 |
| H4 | saving a Thread also includes the LEGAL TABLES OF ITS ARENA, including call and native descriptors; the arena owns them, not R0's fields; they are not auto-added to an arbitrary S | :1130–1131 |
| H5 | namespace and walk maps, native stack addresses, cached expression results are NOT portable values of the source graph | :1132 |
| H6 | `sys\fromLmx` uses the common parser and builder, canonical strings and link restoration | :1133 |
| H7 | module and entry identifiers and source paths are saved INSTEAD of the previous process's machine addresses | :1134 |
| H8 | ABI-compatible ready binaries may be relinked without translation only with a MATCHING TypeRef ABI | :1135 |
| H9 | type descriptions serialize as FULL REQUIREMENTS, not old-process addresses; restore interns them, re-threads prefixes and saved TYPE refs; equal full requirements get ONE canonical address of the new context | :1136–1138 |
| H10 | native modules must match TypeRef width and alignment; the old four-byte integer-prefix ABI requires migration | :1139–1140 |
| H11 | capacity may be restored equal to length without changing the normalized type | :1140–1141 |
| H12 | a diagnostic dump that loses empty elements or unnamed cycles is NOT this codec merely because its text is readable | :1142–1143 |

Acceptance rows attached to the same contract:

| requirement | file:line |
|---|---|
| «Замыкание парсера»: empty and blank-only physical strings close on the local root; comments/literals/Mix/pairs/EOF/source coordinates keep their contracts (the grammar-side half of the boundary) | kernel-implementation.ru.md:1218 |
| «Кодек и явная компиляция»: round-trip source forms and graph identity; process-local rebinding; no automatic native invalidation; the compile/endturn and cleanup boundary | :1227 |
| The audit table's standing replacements the codec must not regress: canonical string pointers instead of numeric id codes (§4), names by actual record addresses with per-operation namespace maps (§5), one stream of arena records with type from the record's TypeRef (§2), flat Array header with existing capacity and call tables (§3.1) | :1145–1171 (§9, table from :1154), rows as cited |

## 3. The same contract in the semantics spec (complementary lines)

| requirement | file:line |
|---|---|
| `toLmx` picks the name record that restores the ORIGINAL NAME BYTES in `fromLmx`; an external `a+b` needs an explicit string name; valid empty name, two-quote name and unnamed place are kept apart | LMX_semantics.ru.md:2670 |
| The output is the WHOLE current clean graph of any Structure and any L3Thread: all written methods, Expression with square-bracket content, canonical names, comments, grouping boundaries; P0 places existing `{#MIX}` marks by anchors; without marks the output ends after the graph print; on re-read the full meaning survives, including literal contents, comments and Mix bindings; only formatting whitespace may differ; `import`/`copy`/`merge` records survive; terminal primitives restore from type+value+name; blank lines only at intended full-root document boundaries | :2672 |
| For a Thread: all arena tables incl. call tables and native descriptors (arena-owned, not R0); order and empty slots, shared links, cycles, names and typed values — a restorable CURRENT graph, not a print of a similar source; no hidden data: everything in the Structure's `void*` storage, `length`/`parent` printed from the formed text; the NAME TABLE is restored by `fromLmx` from the text; the kernel's own tables are themselves Structures of the clean graph; portable C comes via L3/L2 → L1 → C with no hidden static mirror | :2674 |
| `fromLmx(text)` — one input for the text of any Message, including an ordinary source file, and for `toLmx` output; file and memory text through the SAME P0 and builder; result names bound to the receiving process's canonical strings; restart restore on the same platform without retranslating the whole program; the result is an ordinary value (read/compose/edit/interpret at runtime, no `sys\compile`, no separate check, no endturn); the interpreter checks only reached operations; saved native descriptors bind to a ready binary module + ABI entry names, old machine addresses are not copied; L1/C paths survive as data; restore keeps value and the FULL normalized type requirement, interning equivalent descriptions and re-threading TypeRefs; a restored fixed Array has NO capacity; dynamic may take capacity=length without a reserve entry; written sizes are kept, unset ones are not guessed; attach in the same context keeps existing links per the ownership/lifetime contract | :2679 |

## 4. The separation, stated once

| side | what it proves | what it does NOT touch |
|---|---|---|
| The grammar's text cycle (plan :483–496) | the parser + builder + a graph printer round-trip in one process: structure, roles, expressions, types, values, names, parent, shared targets, comments, source ranges and separator returns | H4–H11: arena tables and call/native descriptors, native rebinding by ABI, TypeRef interning with re-threading, ABI width/alignment, capacity restore, module/entry id persistence, mutated-graph state (H1's empty slots and cycles of a graph that has been edited at runtime), H3's no-silent-substitution after explicit mutations |
| The kernel state codec (§8 #codec) | the FULL current state of a graph/thread — including what only the kernel owns — restored into a possibly new process | the grammar-stage receipts: it presumes the text cycle already holds and adds the state dimension; its failure modes (H12) are exactly the dumps that look readable but drop empty elements or unnamed cycles |

Practical consequence for the current slice: the roundtrip receipt of the criterion (plan :481) is a GRAMMAR-stage
receipt; §8's H4–H11 lines belong to the kernel stage (plan «Критерий перехода к ядру» :481 hands over to
#kernel-complete-20261127) and are not satisfied or refuted by any `p0`/`toLmx` print comparison run today.

