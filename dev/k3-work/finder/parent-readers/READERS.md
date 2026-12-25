# Readers of the `parent` header, kernel only (origin/main ebc6b68a3)

For fable_pc. Scope: lmx-dev/kernel-3/kernel/*.lm2 at origin/main ebc6b68a3. Read-only search by grep plus reading the cited lines; no edits, no runs.
"Enclosing" = the nearest label above the line (case or method header), not the whole group.

Counts: 1132 lines mention `parent`; 443 of them are not comments. The table below covers every reader I read line by line. The remaining non-comment reads are NOT classified here (see section 5). So the answer N is a lower bound on the files named in section 5.

## 1. Comparisons of a `parent` with the arena root (or a value from the root record)

| file:line | enclosing | what the code does |
|---|---|---|
| graph_tool.lm2:694 | number: (:691) | `if: parent = state\arena\root` gives -3 (the root of the arena). A spelling's parent = root gives -3 today; with 0 it gives -2 (`parent = 0`, :693). Callers that pass `object\parent` for objects: graph_tool.lm2:1126, :1292, :1311, :1348, :1619. |
| graph_tool.lm2:1326 | characters: (:1323) | `if: state\named = object && object\parent = arena\root`: THIS is how the code recognises a spelling (a string or Array whose parent is the arena root). With parent 0 the spelling is no longer recognised here. |
| interpreter_post.lm2:341 | (post answer path) | `first\parent != root` where `first` is a Structure found by name (not a spelling). Not affected. |
| walk.lm2:14236 | holds: (:14234) | climbs `top\parent` while it is not 0 and not `root`; then tests whether the top is a cell of root. A spelling under root would stop at the spelling itself. UNCLEAR whether `found` can be a spelling. |
| executor.lm2:36 | (executor) | `parent_arena\root != 0` compares the ROOT RECORD with 0, not a parent header. Not affected. |

## 2. Reads of a parent of a value that is, or may be, a characters record

| file:line | enclosing | what the code does | notices parent 0? |
|---|---|---|---|
| graph_tool.lm2:1126, :1292, :1311, :1348, :1619 | (kept/taken/made cases) | pass `object\parent` to number(), see section 1 | yes (via :694) |
| graph_transfer.lm2:451 | copy method, case @KernelArena: (:393) | creates the copy with `parent(old)` as its parent | yes: the copy gets 0 instead of the copied root |
| graph_transfer.lm2:463-468 | same | `if parent(old) != 0`: copies the parent through context_value\copy and sys.changeParent; with 0 the copy is not reparented | yes |
| graph_transfer.lm2:552-556 | filled: (:524) | climbs `old\parent` for the lexical chain of a body; `old` is a Structure carrying a body, so probably not a spelling | UNCLEAR (probably no) |
| collection.lm2:702 | scan: (:697), state_item_family | `push(state parent(item))` for ANY item (after the chunk check). push(0) returns 0 at collection.lm2:673, so a 0 parent is simply not followed, and the root is no longer pushed through a spelling. | yes |
| collection.lm2:107 | mark: (:91) | `push(state parent(box))` for a Post box (a Post, not a spelling) | no |
| retention.lm2:172 | @KernelLmx: (:151) | for a characters or Structure owner, passes `parent(item)` as the owner value to scratch_owner_records_value\record | yes (value 0 instead of root) |
| reparent.lm2:290 | @KernelArena: (:266) | `follow(..., parent(item), @(item\parent))` for characters or Structure homes: the climb reaches the arena root record today (speed's finding) | yes |
| reparent.lm2:53, :134, :160 | (thread climbs) | `Thread\item_to_ref_lmx\parent(current)` climbs Thread items, not spellings | no |
| names.lm2:355 | find: (:349) | `owner = parent(structure)`, but only after `type_of(structure) = structure kind`: a spelling never reaches it | no |
| records.lm2:270 | up: (:267) | `owner_above_to_ref`: returns `owner\parent` for a Structure; the caller's argument type is Structure by its comment | UNCLEAR |
| walk.lm2:83, :9168, :15339, :20871 | (top climbs) | `while top\parent\parent != 0` / `root := top\parent`: climbs to the top of the graph | UNCLEAR (only if the climbed value can be a spelling) |
| walk.lm2:9555, :15207, :16355 | supplied_above: (:9550) and others | `while root\parent != 0: root := root\parent` (climb to the top) | UNCLEAR |
| writer.lm2:683, :690, :708, :713 | pathed: (:667) | `step := step\parent` climbs to the root of a path | UNCLEAR |
| writer.lm2:749-763 | else: (:723) | chains from the root down of target and holder; `parent_of`, `nearer` compare Structures | UNCLEAR (probably no) |
| writer.lm2:262, :1870 | (walk place, above) | `state\walk\place\parent`, `above := above\parent` | UNCLEAR, not read in full |

Not read line by line (their parent reads are NOT classified here; the file counts are non-comment reads of `parent`): walk.lm2 189 (only the root climbs above are checked), interpreter.lm2 56, unit.lm2 33, operations.lm2 21, l1_emit_fn.lm2 14, thread.lm2 13 (its own accessors), graph_put.lm2 9, executor.lm2 8, builder.lm2 6, l1_graph.lm2 5, exchange.lm2 5, deliver.lm2 5, turn.lm2 4, tool.lm2 4, reparent.lm2 4 (above), message.lm2 4, executor_mail.lm2 4, translator.lm2 3, catalogue.lm2 3, calls.lm2 3, stub.lm2 2, reader.lm2 2, l1_path.lm2 2, collection.lm2 2 (above), walk_text.lm2 1, settle.lm2 1, retention.lm2 1 (above), records.lm2 1 (above), post.lm2 1, orphan.lm2 1, names.lm2 1 (above), manager.lm2 1, interpreter_post.lm2 1 (above), interpreter_numbers.lm2 1, door.lm2 1, graph_transfer.lm2 8 (above, plus :20-31 thread chain, not spelling).

printer.lm2 and ownership.lm2: no non-comment `parent` read at all (grep).

## 3. Makers that pass `arena\root` (or a field of it) as the parent

Parent position confirmed for each (create(arena, type, PARENT, ...) or create_shape/create_array(arena, PARENT, ...)):
- names.lm2:168 spelling: `Records\arena_description_parent_count\create(arena characters arena\root count)` (YES, the spelling maker)
- message.lm2:102 description, count (confirmed; the type is `description`, not checked as characters)
- post.lm2:30 box (confirmed)
- service.lm2:32 service (confirmed)
- deliver.lm2:137 item (confirmed)
- types.lm2:359 roots\types (confirmed)
Complete list added (all with `arena\root` or `scratch\root` in the parent position):
- arrays.lm2:292; common_table.lm2:23; conversion_index.lm2:18 and :115; conversion_table.lm2:48; modifiers.lm2:66; tables.lm2:115; types.lm2:602, :642, :1948
- execution_roots.lm2:14; l1_headers.lm2:242, :299, :349; l1_state.lm2:103, :121, :259
- checkpoint.lm2:15; collection.lm2:17; graph_transfer.lm2:89, :116; reparent.lm2:88; retention.lm2:152, :153 (all `scratch\root`)
- post.lm2:68 `Graph\arena_parent_count\create(private_arena private_arena\root 0U)` (the root of a private arena)
- UNCLEAR: types.lm2:305 `create(arena root 1U)`, where `root` is a local (not checked); stub.lm2:317 `Thread\arena_graph_limit\create(arena root ...)`, not a parent argument (probably a root graph, not checked).
- Not a root: arrays.lm2:664, :691; reparent.lm2:445, :472 (`create(arena 0 0U)`): parent 0. arrays.lm2:450, :637 (`... 0 length ...`): parent 0.
Note: spellings with a non-root parent exist: `Arrays\arena_description_parent_count_source\create(arena description 0 count 0)` (arrays.lm2:664, :691) passes parent 0 for a description that may be characters.

## 4. Collection: does marking or sweeping follow a `parent` header?

YES, marking follows parent headers:
- collection.lm2:107 (mark:, :91): `push(state parent(box))`: the parent of a Post box is pushed to the mark stack.
- collection.lm2:702 (scan:, :697, state_item_family): `push(state parent(item))`: the parent of every item of a family is pushed.
- The push itself: collection.lm2:668-679: `push` ignores value 0 (:673) and values that are not swept (:678). So a 0 parent is ignored, and the root record is no longer pushed from a spelling.
- The sweep: no `parent` read found in collection.lm2 beyond these (its other `parent` lines are create calls, :17, and the Post arena at :158).

## 5. Answer

readers that would notice a spelling's parent becoming 0: 7 (graph_tool.lm2:1326, graph_tool.lm2:694 with its five callers counted as one, graph_transfer.lm2:451, graph_transfer.lm2:463, collection.lm2:702, retention.lm2:172, reparent.lm2:290).
Unclear (not decided here): walk.lm2:14236, walk.lm2:9555 and the other root climbs, writer.lm2:683-713, writer.lm2:749-763, records.lm2:270, graph_transfer.lm2:552-556, and types.lm2:305.
The count is a lower bound: section 2's last paragraph lists the files whose parent reads I did not classify (walk.lm2 is the largest: 189 reads).
