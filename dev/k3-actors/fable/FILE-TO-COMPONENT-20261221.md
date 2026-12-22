# Every file of the kernel with its component (fable_pc, 21 December 2026)

Ordered by Opus for the commit that lays out `src/` ([AFTER-THE-BOOTSTRAP](AFTER-THE-BOOTSTRAP-20261221.md), section 5).
Paper only; nothing is moved by this page. **D**: the component of a file is my decision from its head comment, its
group and who names it, set against the row of the component in `docs/spec/CORE.md` 0.4 («A component is one folder of
`src/kernel/`»). It replaces [the table of 18 December](COMPONENTS-20261218.md), which had 105 files.

**The files.** The 97 of `lmx-dev/kernel-3/kernel/` at 4fbf7431e and the two of `dev/k3-work/coder/kernel-3/kernel/`
that are in publication (`graph_put`, `graph_tool`). Since 18 December 23 files left (the old Binding, Expression,
Typing, Extent, the lowering and the translation shells, `counts`, `manager_running`, `operator_registry`,
`l1_callee`) and 15 came. I read the head comment of each of the 15 and of the two; for the others I rely on the
table of 18 December and reread the heads of the doubtful ones. A plain row has no note.

## arena

| File | Lines | Note |
| --- | ---: | --- |
| `arena` | 507 |  |
| `checkpoint` | 77 | «mark and revert» |
| `ownership` | 176 | «attachment of a donor arena» |
| `tables` | 137 | the service tables of an arena |
| `memory` | 170 | **no row names it.** The kernel's wrappers of allocation and of the atomics; `arena` is its first user. Proposed here |

5 files, 1067 lines.

## types

| File | Lines | Note |
| --- | ---: | --- |
| `types` | 1640 |  |
| `conversion_index` | 177 | «the conversion table» |
| `conversion_table` | 215 |  |
| `frame_types` | 58 | doubtful: a description made for one call («local Structure requirements»); its user is the frame of a call, so `binding` is the other candidate |

4 files, 2090 lines.

## records

| File | Lines | Note |
| --- | ---: | --- |
| `records` | 264 |  |
| `runtime_records` | 77 |  |
| `record_words` | 34 |  |
| `arrays` | 384 | «storage of Structures and Arrays, fixed and dynamic allocation, resize» |
| `array_commit` | 79 | doubtful: Array storage, but its one use is the dynamic evaluation of `actual_attempt` (`interpreter`) |
| `array_snapshot` | 98 | doubtful, as `array_commit` |

6 files, 936 lines.

## names

| File | Lines | Note |
| --- | ---: | --- |
| `names` | 603 |  |

1 files, 603 lines.

## parser

| File | Lines | Note |
| --- | ---: | --- |
| `reader` | 2663 | the one parser |
| `scan` | 1603 |  |
| `text` | 95 | the characters of a source |
| `literal` | 797 | «literals» |
| `numbers` | 704 | the table of the spellings of bare numbers and its one constructor: «literals» |
| `square_parts` | 111 | the view of what a square holds («reads the square brackets as written structure») |
| `source_document` | 1659 | **mixed, see below:** the document of a reading stays; the P0 parse in the same group leaves |
| `parser` | 122 | **leaves with P0, but for three call sites:** it is the group `P0Support` alone now (122 lines); `reader.lm2` names it twice and `scan.lm2` once |
| `fields` | 1448 | **leaves with P0:** the field reader of P0; only `source_document.lm2` names it |
| `parser_service` | 225 | **stays; corrected by the lead on 21 December.** «The parser in a Thread of its own (design/stage-2-parser/PARSER-THREAD.md; the author, 8 December)»; R0 starts it (`executor.lm2:129`). It goes onto the Reader: its one call into the P0 parse is `parse_borrowed` (line 103). Here and not in `thread`: that row holds the mechanism of Threads and mail, and this file is the parser's own face to other Threads |

10 files, 9427 lines.

## graph

| File | Lines | Note |
| --- | ---: | --- |
| `graph` | 70 |  |
| `builder` | 1107 |  |
| `fold` | 770 | «The builder uses the common grouper to fold known built-in expressions» |
| `admission` | 683 | doubtful: its head says «The translator's admission», but the Builder settles a declared place by it («records primitive values») |
| `l1_graph` | 594 | **the name misleads:** it holds the one method that reads a text for the kernel, the Reader and then the Builder, which is the body of `sys.fromLmx`. On 18 December I had it under `l1` |
| `printer` | 1394 | the canonical text of the fields of a Structure |
| `writer` | 1104 | `sys.toLmx` |
| `graph_walk` | 170 | the walk of a graph for a writer; the Writer and the graph tool ask it |
| `syntax_graph` | 89 | «the constructors that the kernel's own start calls» |
| `graph_put` | 1150 | (coder's folder) the commands that build a graph without a parsing: «the constructors that the kernel's own start calls» |
| `graph_tool` | 2450 | (coder's folder) writes a graph as the code of those commands, as `writer` writes it as text. The other candidate is `src/tool/`; I take `graph`, because the product needs it whenever a program is to carry its graph as commands |

11 files, 9581 lines.

## expression

| File | Lines | Note |
| --- | ---: | --- |
| `operations` | 563 | **moved from `parser`:** since the old `expression.lm2` left, this is «the one semantic grouper»: the operations of a list, built as it is read |
| `operand` | 85 | «operator shapes» |
| `static` | 873 | the arithmetic of a known integer by the rules of the operations; `fold` and the walk call it |

3 files, 1521 lines.

## binding

| File | Lines | Note |
| --- | ---: | --- |
| `modifiers` | 77 | «The binder's walk supplies one ordinary association head per modifier» |

1 files, 77 lines.

## translator

| File | Lines | Note |
| --- | ---: | --- |
| `walk` | 6085 | the one walk that writes a method; **it also holds the binding of names** (see below) |
| `walk_text` | 337 |  |
| `translator` | 343 | `sys.translate`, `sys.compile` |
| `unit` | 1302 |  |
| `unit_check` | 146 |  |
| `unit_declarations` | 205 |  |
| `unit_text` | 54 |  |
| `calls` | 74 | «native descriptors and their table» |
| `lower_text` | 164 | the buffer of the L1 text (`LowerOut`); the name is of the old road, the lead's decision 3 of 20 December gives it a name of the new one |
| `target` | 20 | the target a unit is declared for |
| `sys` | 41 | **two rows name it:** `graph` has `sys.toLmx` and `sys.fromLmx`, `translator` has `sys.translate` and `sys.compile`. It is one group of 41 lines that only calls the others. Proposed here, whole, as the last of the two |

11 files, 8771 lines.

## l1

| File | Lines | Note |
| --- | ---: | --- |
| `l1_cname` | 129 |  |
| `l1_emit_decl` | 793 |  |
| `l1_emit_expr` | 1460 |  |
| `l1_emit_fn` | 633 |  |
| `l1_emit_header` | 371 |  |
| `l1_emit_stmt` | 1007 |  |
| `l1_headers` | 958 |  |
| `l1_path` | 90 |  |
| `l1_platform` | 129 |  |
| `l1_state` | 326 |  |
| `l1_text` | 366 |  |
| `l1_unit` | 89 |  |

12 files, 6351 lines.

## cdoor

| File | Lines | Note |
| --- | ---: | --- |
| `cdoor` | 20 | the words of a door: `c.T`, `py.T` |
| `cdoor_records` | 16 |  |
| `atomic_doors` | 23 | the prototypes of the atomics as records |
| `l1_receivers` | 342 | «the receivers that print C declarations»; named `l1_` because the L1 writer calls them |
| `layout` | 852 | doubtful: the records of the kernel's own layouts, which every file imports; here by «The facts of the C interface are records written in LMX» |
| `thread_tls` | 3 | doubtful: three lines, the `sys.c\tls` record of the current Thread; `thread` is the other candidate |
| `callback` | 227 | doubtful: the LMX side of `sys.c\callback`; its packet lives in a Thread's arena, so `thread` is the other candidate |
| `platform` | 346 | **no row names it.** Wrappers of the C library and of the OS (files, streams, sleep). Proposed here, doubtful: the row holds records and receivers, not wrappers |

8 files, 1829 lines.

## interpreter

| File | Lines | Note |
| --- | ---: | --- |
| `actual_attempt` | 210 | «one dynamic evaluation of one occurrence» |

1 files, 210 lines.

## thread

| File | Lines | Note |
| --- | ---: | --- |
| `message` | 177 |  |
| `thread` | 842 |  |
| `thread_mail` | 146 |  |
| `post` | 790 |  |
| `deliver` | 253 |  |
| `schedule` | 68 |  |
| `turn` | 71 |  |
| `executor` | 432 |  |
| `executor_mail` | 291 |  |
| `manager` | 179 |  |
| `running_lane` | 73 |  |
| `running_work` | 124 |  |
| `service` | 322 |  |
| `settle` | 206 |  |
| `orphan` | 226 |  |
| `child` | 211 |  |
| `reparent` | 482 |  |
| `process_deadline` | 98 |  |
| `stub` | 170 | «the start of R0 under the stub» |
| `execution_roots` | 46 | «roots» |
| `retention` | 282 | the roots of the collection |
| `collection` | 651 |  |
| `graph_transfer` | 453 | **moved from `graph`:** the copy of a graph into another arena. Its callers are `child`, `message` and `reparent`, and it walks the parents of a Thread (`graph_transfer.lm2:15-27`) |
| `clock` | 57 | **no row names it.** Its users are the schedule and the limits of a Thread. Proposed here |

24 files, 6650 lines.

## src/tool/ (no component)

| File | Lines | Note |
| --- | ---: | --- |
| `tool` | 470 | the build tool. «`tool/` the build tool and the build recipe» (`CORE.md` 0.3). See the question below |
| `recipe` | 83 | the reader of the fields of a recipe; goes with the tool |

2 files, 553 lines.

## Apart: what fits no row, or two

| File | The matter | Proposed |
| --- | --- | --- |
| `memory` | no row holds the kernel's own wrappers of C doors | `arena` (its first user: allocation) |
| `platform` | the same: files, streams, sleep | `cdoor`, doubtful |
| `clock` | the same: the clock | `thread` (the schedule and the limits read it) |
| `sys` | two rows: `graph` names `sys.toLmx` and `sys.fromLmx`, `translator` names `sys.translate` and `sys.compile` | whole in `translator`: one group of 41 lines that calls the others; splitting one group over two folders gives nothing |
| `tool`, `recipe` | no component: `CORE.md` 0.3 gives them `src/tool/`, «the build tool and the build recipe» | see the question below |
| `layout` | the records every file imports | `cdoor`, by «The facts of the C interface are records written in LMX»; **for the lead:** it is read by all, so its folder decides nothing but its place in the text |

**The question of `src/tool/` (for the lead).** The tool reads the folders of the recipe flat, each under the one
folder of the components (`kernel/tool.lm2:133-136`), and a name in the recipe is a word, so `kernel/arena` cannot be
written there. With the folder of the components `src/kernel`, a file in `src/tool/` is outside what the tool reads.
Two ways, neither adds anything to the tool:

1. `tool.lm2` and `recipe.lm2` are joined, before the root line, into the program file `src/tool/tool-program.lm2`.
   This is what the tool's own head says of its fourth launch value: «the file whose root is R0, the tool's own
   source in a self-translation» (`kernel/tool.lm2:27`). Then a program that is not the tool (every test) does not
   carry the group Tool. It needs one run: a program file that holds groups before its root code, generations equal.
2. They stay files of a component, `translator`, and `src/tool/` holds the recipe file and the program file only.

I take the first if its run is green, the second otherwise.

## Moved since the table of 18 December

| File | Was | Is | Why |
| --- | --- | --- | --- |
| `operations` | `parser` | `expression` | the old grouper left; «The one semantic grouper, operator shapes and priorities» is this file now |
| `l1_graph` | `l1` | `graph` | it is the body of `sys.fromLmx`, the Reader and then the Builder |
| `graph_transfer` | `graph`, doubtful | `thread` | the copy between the arenas of Threads; I read it whole today |

## What leaves with P0

| File | State | What stays behind |
| --- | --- | --- |
| `fields` (1448) | leaves whole | nothing: only `source_document.lm2` names `Fields`, on 16 lines |
| `parser_service` (225) | **stays** (my first table had it leaving; the lead's correction) | it is the author's parser in a Thread of its own. Line 103 calls `Parser\arena_source_count\parse_borrowed`, which leaves; the call becomes the Reader's read. Its other call into the file, `document\close`, is one of the seven |
| `parser` (122) | leaves, but for one method | it is the group `P0Support`. `source_document.lm2` names it on 86 lines and `fields.lm2` on 2. The Reader (`reader.lm2:97`, `:102`) and `scan.lm2:1201` call ONE method of it, `position_in_slice`; that method moves to `text` |
| `source_document` (1659) | **mixed** | the group `Parser` holds two things. The document of a reading stays: `open`, `close`, the diagnostic, the position, `append`, `field`, the levels (the Reader, the tool, the stub, the translator and `l1_graph` call them). The P0 parse leaves: `parse`, `parse_borrowed`, `parse_begin`, `parse_file`, `parse_append`, `parse_continue`, `read_line` and what only they call, the 16 lines into `Fields` among it. I did not trace it method by method; `unit_reach.py` on the checker's unit, once the checker no longer falls back to P0, gives the exact list |

After that the group of the document should not be called `Parser` (**for the lead**: the name; `SourceDocument`
is the name of its file).

## Two things the table shows

- **`binding` holds one file, `modifiers`.** The row says «The namespace walker, visibility, resolution of the
  target, DATA frames, the one actual sequence … Both consumers use it». Since the old Binding left, that work stands
  inside `walk.lm2` (the index of names `ScopeIndex`, the pass over the actuals, the hidden formals). For the first
  build this is right: there is one consumer. When the interpreter comes (stage 4), what both consumers need moves
  out of the walk into `binding`. Nothing to do now; said so that the empty folder is not read as a finished one.
- **`interpreter` holds one file that nothing reaches,** `actual_attempt`, with `array_commit` and `array_snapshot`
  (`records`) as its only helpers. They are components ahead and stay.

## Totals

| Component | Files | Lines |
| --- | ---: | ---: |
| arena | 5 | 1067 |
| types | 4 | 2090 |
| records | 6 | 936 |
| names | 1 | 603 |
| parser | 10 | 9427 |
| graph | 11 | 9581 |
| expression | 3 | 1521 |
| binding | 1 | 77 |
| translator | 11 | 8771 |
| l1 | 12 | 6351 |
| cdoor | 8 | 1829 |
| interpreter | 1 | 210 |
| thread | 24 | 6650 |
| `src/tool/` | 2 | 553 |
| **all** | 99 | 49666 |

The recipe line of `src/` is then the one `recipe.lm2:4` carries, with `interpreter` after `cdoor`:
`components: arena types records names parser graph expression binding translator l1 cdoor interpreter thread`.

## The trace of `source_document.lm2` (asked by the lead, 21 December, evening)

Made by a script over the file at 4fbf7431e and checked by reading the seven bodies; nothing was run. The file
is the one group `Parser`: 44 sub-groups, 84 methods, 1 660 lines. A method **stays** when a file of `kernel/` that
stays calls it by path (every file but `source_document`, `fields`, `parser`, `parser_service`; coder's `graph_put`
and `graph_tool` were read too), or when a method that stays calls it. The calls inside the file were followed in
three spellings: `Parser\group\method`, `group\method`, and a bare `method(` inside its own sub-group.

**Seven methods stay, and nothing else.** They call no other method of the file but one another, and none of
them names `Fields` or `P0Support`:

| Method | Lines | Called from |
| --- | --- | --- |
| `arena_source_count\open` | 14-37 | `reader` |
| `document\close` | 77-79 | `reader`, `l1_graph`, `stub`, `tool`, `translator` |
| `document_code_line_column_message\set_diagnostic` | 87-100 | `reader`, `scan` |
| `document_bytes_alignment\zeroed` | 465-470 | `reader` |
| `document_to_int\out_of_memory` | 988-990 | `reader` |
| `document_written\append` | 1307-1311 | `reader` |
| `document_number\append` | 1317-1326 | `reader` |

That is the document of a reading: it is opened over a text, takes a diagnostic with its place and its message,
gives zeroed bytes of its scratch arena, and is closed. About 110 lines with the heads of their sub-groups.

**The other 77 methods leave with the P0 parse,** 1 331 of the 1 660 lines: the four entries
(`arena_source_count\parse`, `parse_borrowed`; `arena_to_ref_P0Document\parse_begin`;
`arena_path_to_ref_P0Document\parse_file`), the stream (`parse_append`, `parse_continue`, `state_new`,
`stream_wait_place`), the reading of lines, levels, comments and delimiters (`document_to_int\advance` …
`close_top`, the `document_line_start_line_end*` and `document_level*` groups, the queue of comments), and the
bodies and fields that `fields.lm2` builds through (`body`, `field`, `append`, `word`, `atom`, `comment`, `skip`,
`close`, `made`, `group`, `composite`, `frame`, `disabled`, `square`, `quote_marks`, `quoted_mark`, `attach`,
`installed`, `comment_at`, `pointer_source_offset`, `copy_payload_diagnostic`, `grown`). Nineteen of them are called
from `fields.lm2`, which leaves in the same step, or from `parser_service.lm2`, which stays and calls one of them,
`parse_borrowed`; that call goes onto the Reader first. Counting `parser_service.lm2` among the files that stay
changes nothing in the seven: besides `parse_borrowed` it calls only `document\close`.

**What still holds them: the tests.** 26 files of `tests/` name a method that leaves or one of the groups `Fields`,
`ParserService`, `P0Support`; 12 more name only the seven.

| Tests | What they name |
| --- | --- |
| `builder_pair`, `p0_right_tail`, `parser_parallel`, `syntax_check`, `definition_collision_check`, `parser_random`, `parser_service` | `arena_source_count\parse` |
| `p0_colon`, `parser_set`, `parser_stream` | the stream: `parse_begin`, `parse_append`, `parse_continue`, `parse_file` |
| `parser_output` | `parse_borrowed` and the bodies (`skip`, `frame`, `composite`, …) |
| `flat_driver`, `flat_unit_probe`, `forms`, `recipe`, the ten `l1_*` tests, `l1_two_routes` | one of the three groups by name; I did not open each line, a comment may be among them |

The file can be cut when none of these names a method that leaves. `syntax_check` is among them: its fall back to
P0 (`tests/syntax_check.lm2:31-38`) is the last use on the road of the service.

**The records of `layout.lm2`.** Twelve records carry the name `P0…`. Files that stay name two: `P0Document`
(`reader`, `scan`, `l1_graph`, `stub`, `tool`, `translator`) and `P0Slice` (`scan` alone). The other ten
(`P0Body`, `P0Comment`, `P0Context`, `P0Delimiter`, `P0Fence`, `P0Field`, `P0Layout`, `P0Level`, `P0Quoted`,
`P0Stream`) are named by no file that stays and leave with the parse. `P0Document` then keeps the fields the seven
methods and the Reader read; `open` writes `source_room`, `incomplete` and `stream` (lines 30-36) only to clear
them, so whether they stay is seen when the Reader's reads of the record are listed (not done by me).

**D, the step that follows from it.** In the commit where the last test leaves P0: `source_document.lm2` keeps the
seven methods under the group name the lead chose, `Document`; `parser_service.lm2` reads by the Reader; `fields.lm2`
and `parser.lm2` leave, the one method `position_in_slice` moving to `text` first (it is called at `reader.lm2:97`, `:102` and
`scan.lm2:1201`); the ten records leave `layout.lm2`. Proof: generations 2 and 3 equal, and the C of generation 2
differs from the one before only by the lines of the renamed group, since the unit already reaches none of the 77
(to be confirmed by `unit_reach.py` on that commit, which I did not run).
