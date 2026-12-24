# root_call_write: `\sumPtr := @(SumContext\sum)`, then a call (coder, 24 December; design agreed, no code yet)

Today on join199 (tool t199): `root_call` 0; `root_call_write` 15 «the field is a declaration that is not one record sumPtr».
Each method copies the root declaration into a local C variable (`SumSignature sumPtr = &l_…sum;`): the graph's cell is not read.

## Agreed with fifth (one letter, after fable_pc COMPILED-CODE-AND-THE-GRAPH-20261224.md)

(One rule, not two: point 1 below says WHICH cells are records; the first line here says WHAT the record of a signature place holds.)
- The cell of a place whose declared TYPE is a signature of the graph (`@`, `lmx`) holds the Structure's address, by the TYPE, not by what is inside.
- The call: actuals as addresses of the values (as interpreter.lm2 about :5201), `int` result and failure,
  `Calls\row_thunks_count_actuals_result_failure_graph\call(Tables\arena_key\native_row(arena, address), c.lm_native_thunks, count, actuals, &result, &failure, graph)`.
- `graph`, the last argument, is the `parent` of the referred Structure, read at the call (share 1: a method gets its owner), not the caller's `lm0_graph`.
- The arena is the running Thread's only. No row, or the thunk answers 1 (also for takes & 6: hidden places or throws): a failure told by words with the name, never a jump.
- Write it as ONE method of the walk that takes the expression of the Structure's address; fifth calls it at the other places.

## Parts
1. The root declaration's cell as one record with the method Structure's address (builder and the graph commands).
2. The method of the call by row (walk).
3. The read in a method and the write `\sumPtr := @(…)` on that cell; a write in one method is read in another.
4. Cases: root_call and root_call_write, from programs/ and from tests/.

## The five points of fable_pc (24 December), before the code

1. **One rule for the cell.** Every pointer place whose initializer is 0 or the address of a Structure of the graph (`@(path)`), at any level, `link :@Model 0` with it, is made by the graph's builder into ONE record holding that address; never «a signature place at the root». The book allows it: in a numeric initializer the builder computes and stores the value (LMX_semantics :661; :1173). The written `@(…)` is gone in favour of its value (:661).
   - (a) a target declared below the place gives the same record as one above it;
   - (b) `sys.toLmx` prints a path equal to the written one, never a number; after `\sumPtr := @(Other\m)` the new path; `pair` holds for the program (no Structure twice in the graph, none missing);
   - (c) graph_transfer.lm2 maps the address in the record to the copy's Structure; a case in a made Thread.
   - Before the code, a count (haiku): how many declarations change their kind by this rule in the kernel's graph and in three programs.
2. **The bare name and the graph's place are two places** (LMX_semantics :3520-3525, :3555-3559): `\sumPtr := …` writes the cell; the bare `sumPtr(…)` calls through the activation's own place, filled from the cell when the method was entered (today's fault: it is filled from the written initializer). Case that tells them apart: a second method `diff`; method A writes `\sumPtr := @(SumContext\diff)` and then calls the bare `sumPtr(a := 5, b := 3)` (8, the value at entry); method B, called after, calls the bare one (2). `\sumPtr(…)` if that form is written (2).
3. **Result and shape.** The local of the result has the result TYPE of the place's signature, not `int`. Before the call the row's shape is compared with the shape of the place's signature (known at translation); unequal is the same failure by words.
4. **`takes & 6`** is a valid program failing at run: its words say «not written yet» with the method's name; a row of NOT-WRITTEN-YET owned by fifth (the one entry of a row for a method with hidden places); a red case by those words stands now.
5. **The channel of the failure** is the one compiled code already uses for a check at run (:1454: a null pointer, an array index, …); no new one.

## fable_pc read cdc9225e0: the five points stand; the order

1. The count of point 1 first (haiku), two columns: DATA fields, CODE locals (the kernel's graph and three programs), with the change of the graph's text size and of the ready C; to fable_pc and Opus before part 1.
2. Name here the readers of a local's declaration that do not take the record kind as they do for `i :int 0`.
3. Then the parts as numbered; (a) a target declared below the place, (b) `pair` with the printed path, (c) a made Thread — as cases. The `diff` case and the red case of point 4 go in with part 4.

## After finder's count (POINTER-CELLS.tsv, e143fb76b) and fable_pc's reading of it

- By lines: 496 pointer declarations taken for DATA (130 kernel/, 22 programs/, 295 tests/, 47 site examples): 0 — 233, a Structure — 79, a method — 25, a PLACE — 154, not found — 5. haiku's count over the graph decides the sizes.
- **The rule of point 1 is: an initializer the builder can compute.** This slice does 0 and the address of a Structure (a method is a Structure). The address of a PLACE (`p :@int @k`, `@arr[1]`) stays as today, with today's words: the named remainder of the same rule (a record holding an interior address needs the copier to map it; LMX_blog/q/interior-address-merge-20261217.md).
- (a) has no existing example (every target in a file stands above its place): write a case with the target declared below the place, and one with the target in an included file.

## Part 1: what stands in the way (coder, read, not run; join199)

The builder's settle step (`arena_structure_index_status_to_int\settled`) types a declaration by `Builder\arena_head_status_to_ref_lmx\classify(head status marker structure)`, where `structure` is «the TYPE that the base word of the head names where it names a Structure of the source (the walk resolved it)»; settle passes 0. So for `:@Model 0` or `:@SumSignature @(…)` the builder gets no TYPE, `type = 0`, no record is made, and the pair stays one declaration cell (walk.lm2 about :18143).
The rule therefore needs the Structure's (or signature's) TYPE at settle: either the builder resolves the word itself, or a second settle runs after the walk has resolved names. Which of the two is not decided. The readers of a local's declaration (fable_pc's check 3) are not listed yet.

## Part 1, first state (coder; NOT to lay)

`kernel-3/kernel/builder.lm2` here = join200's plus: `aimed` makes the record also where the TYPE word names a signature `::` and the path reaches a method (new group `arena_level_alias_to_int`; `arena_level_name_to_int` exists already, the same name twice gave «a cast TYPE that is not one system TYPE name»).
Built on join200's working files with t199, generations equal. Run: root_call and root_call_write 15 `record_text` (in the code of the root: the walk does not write such a record), pair FAIL (before the change 3 of 3).
Next: the reader of that record in the walk (`record_text`), then why pair differs; the ready C before and after.

## HOLD on part 1 (fable_pc, 24 December, evening)

The author, verbatim (as fable_pc relayed): «Ты же не собираешься построителем графа выполнять операторы. Операторы выражений там где вычислянтся заранее -- ок, но граф ты даже не знаешь какрй будет runtime»; and on `copy`: «Граф лежит как написан только бещ форматирования».
Whether the builder may put a record in place of a written `@(path)` (`aimed`, `owed`) is the author's to say; fable_pc asks. Part 1 (the extension of `aimed`, shared as de82ed855, NOT to lay) waits. The call by row (one method) and the cases go on. If the answer is «the frame»: the place's value is computed in the frame from the written initializer, and only an explicit store `\sumPtr := …` puts a record into the graph.

## Part 1 CANCELLED (fable_pc, 24 December, evening)

The author, verbatim (as fable_pc relayed): «Путь не должен никуда уходить. Путь остается как есть. То же самое -- зачем построителю графа нужны вообще типы-структуры? Что он от них хочет? Группировщик использует атомы-ссыоки на структуры потому что такие атомы это статичные ссылки в графе назад и вверх. А зачем построителю указатели?»
The builder makes no record with an address and looks up no Structure for a TYPE; `sumPtr :@SumSignature @(SumContext\sum)` stays as written; `owed` and `aimed` go too, after their replacement; nothing new leans on them.
Instead (fable_pc, D; a half page from coder and fifth before code):
- the bare `sumPtr(…)`: the activation's own place, filled in the frame from the WRITTEN initializer (17.3.2, third source); `SumContext\sum` resolved back and up: in compiled code the owner's path of share 1 written into the method, no cell of the graph read. That alone should make root_call right.
- the explicit store `\sumPtr := @(…)`: a write of the graph; from then on the cell holds a record (:2878), so a reader of the graph's place meets a written declaration or a record. How the store and that read are written: the half page.
- points 2–5 stand; (b) `pair` holds by itself where nothing was stored.
Opus places a count first: the acceptance with `owed` and `aimed` off.
