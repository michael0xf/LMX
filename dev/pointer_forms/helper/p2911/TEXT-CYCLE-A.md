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
