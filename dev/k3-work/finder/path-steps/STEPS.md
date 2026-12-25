# Path steps in the clean graph: node kinds, name consumers, kept results, printing

For fable_pc. Scope: lmx-dev/kernel-3/kernel/*.lm2 at origin/main 4f283a15a. Read-only grep and reading of the cited lines; nothing run.
"Method" = the nearest label above the line. Line numbers are origin/main.

## 1. What a path is in the graph

| item | file:line | what the graph holds | fact or unclear |
|---|---|---|---|
| a written path is read as a P0 document | reader.lm2:3543-3561 (`path:`) | the text of `S\field` is read as a document; its one root is the path object; if its TYPE is a Structure, `sys.changeParent(path, head)` | fact |
| the parts of an expression with a path | reader.lm2:2296-2302 (`bare`/`path_end` use site, `parts` Graph of 2 cells) | cell 0 = the first atom (`alone`), cell 1 = the path object | fact |
| the head `\` and the steps | builder.lm2:302-316 | the path is a Frame (`Printer\field\frame`) whose head atom is the word `\` (:304); its `inner[0]` holds the steps: the first cell is the first name, the next cells are the steps (:306-317) | fact |
| a plain step `field` (no index) | reader.lm2:3356-3365 (`atom:`) | an atom record: `Names\arena_bytes_count\intern(spelling)` gives the spelling, `Records\arena_description\fresh(arena Types name)` gives a record of TYPE `name`, bound to the spelling by `Names\arena_address_record\bind` (:3358-3363) | fact: the step's identity is its record address; its spelling is found by the names table |
| a counted step `(i)field` | reader.lm2:3936-3960 (`counted_call:`) and :1808-1815 | a Frame of 2 cells: cell 0 = the group `(i)` (the index, from `state_at_past_to_ref_lmx\group`), cell 1 = the hold; its head word is the interned word after `)` (:3937-3950) | fact: NOT an atom; the `(i)` is a cell of the step |
| the index form `\name[...]` | reader.lm2:3966-3978 | same Frame with kind `bracket` and head `name[` interned | fact |
| the `@T` TYPE path | builder.lm2:300-321 | the path is walked by the Builder's levels: first step by `upward`, then each step by `only` (:316); the TYPE `@T` is then an interned TYPE row of the reached Structure (:320-321) | fact |
| printer field kinds | printer.lm2:9-28 | atom 0, group 5, square 6, frame 13, record 4, declaration 14, composite 15 | fact |

## 2. Consumers that resolve a step BY ITS NAME at their own time

Every name lookup goes through `Names\arena_slot\lookup` (names.lm2:249-258), which calls `Names\arena_address\lookup` (names.lm2:14-27): the cell's value address is the key, the spelling is the answer. Call sites: 790 of `arena_slot\lookup`, 121 of `arena_address\lookup`, in 25 files.

| consumer | file:line (method) | what it resolves and by what | fact or unclear |
|---|---|---|---|
| walk, scan of a container's names | walk.lm2:6100 (`state_container_limit_into_to_int\scan`) | the cells of a container that declare the name wanted, through a name index keyed by the name's address (`state\wanted`) | fact |
| walk, the name index itself | walk.lm2:5989 (`state_container_to_ref_index\get`) | builds the index once per container and kept in WalkState (`state\scopes`, `state\scope_table`, :5994-6011) | fact |
| walk, cell facts | graph.lm2:75-87 (`cell_asked\fill`) | `name := Names\arena_slot\lookup(arena place)` for one cell; the walk reads it into a local record (14 uses in walk.lm2) | fact |
| walk, a path through a pointer | walk.lm2 at 7961971ff (join206 HEAD) :2099-2200 (`state_through_text_to_int`, `state_through_to_int`); not checked on origin/main | `Graph\cell_asked\fill` then `asked\name = step`, per step, each time | fact |
| walk, holder and name | walk.lm2:14118 (`state_holder_name_to_ref_lmx`), :14890 (`state_name_to_ref_lmx`), :17538 (`state_slot_text_to_int`) | name to Structure by the scans above; 22 + 61 + 98 call sites | fact for the method names; the lookups inside not read one by one |
| walk, duplicates refused | walk.lm2:1958, :2168, :2287, :2990 (`met\hits != 1`) | a name with two declarations gives a refusal, not a choice | fact |
| builder, path head and steps | builder.lm2:304, :316 (`Names\arena_slot\lookup(arena first + step)`) | steps resolved at build time through the Builder levels (`arena_level_name_to_ref_lmx\only` / `upward`) | fact |
| interpreter, visible name | interpreter.lm2:349 (`state_name_to_ref_ref\visible`), :76 (`frame_name_to_ref_ref\place`), :112 (`frame_name_to_ref_InterpreterLink\bound`) | a name searched frame by frame, then the bound links | fact for the method names |
| interpreter, slot of a frame | interpreter.lm2:1573 (`state_slot_name_record_to_int\declare`) | `Names\arena_slot\lookup(arena old + position) = name` for each declarer of the frame | fact |
| interpreter, name to Structure | interpreter.lm2:1940 (`state_name_to_ref_lmx`) | name to Structure; 157 lookups in interpreter.lm2 overall | fact for the method name only |
| interpreter, posts | interpreter_post.lm2:341 | compares `first\parent` with the root (not a step name) | fact |
| L1 emitter, step to text | l1_emit_expr.lm2:~1055-1060 (`L1Graph\cell_name\lookup`; file unchanged in join206), l1_graph.lm2:132-140 (`cell_name\lookup`) | the emitter writes `->` and the spelling of each step | fact |
| L1 path, step text | l1_path.lm2:59-86 (`holding\name(up holder)`) | the spelling of a step, used to write the path text | fact |
| writer, cell spelling | writer.lm2:1386-1395, 1635-1645 (`cell:` with kind atom) | writes `Writer\state_name\written(state\walk\name)`; `state\walk\name` is the cell's own name from `cell_asked` | fact |
| graph_tool, printing of a name | graph_tool.lm2:1323-1330 (`characters:`), 8 lookup sites | prints the cell's own spelling; the test for a spelling is `object\parent = arena\root` | fact |
| unit, names | unit.lm2: 35 lookup sites | not read | unclear |

Count: about 1,200 name lookups in 25 files (790 `arena_slot\lookup`, 121 `arena_address\lookup`, plus the wrappers). The consumers above are the families that resolve a step by its name at their own time; they all resolve it again on every call.

## 3. Is a resolution result stored back into the graph?

| what | where | stored in the graph? |
|---|---|---|
| a step's spelling | names.lm2 rows (one address to name relation per arena) | the relation is stored once per name (names.lm2:1-12); a step is not re-named |
| derived name tables | names.lm2 (`arena_to_ref_name_index\addresses`, comment :6-12) | a cache of the rows, rebuilt after revert or collection; NOT a result of a step resolution |
| walk name index | walk.lm2:5989-6011 (WalkState `scopes`, `scope_table`) | kept for one run in the walk's own state; not in the graph |
| interpreter frame places and links | interpreter.lm2:76, :112 | kept on the running frame; not in the graph |
| builder TYPE row for `@T` paths | builder.lm2:320-321 (`Types\...intern(... reached ...)`) | YES: a TYPE row of the reached Structure is interned, so a later consumer reads the row, not the path |
| per-step result (which cell a step reached) | none found | NO: no code stores the cell a step reached back into the path |
So: for step-to-place resolution nothing is stored back into the graph (plainly: no). The one stored result is the TYPE row of a `@T` path, built by the Builder.

## 4. How the Writer prints a step

| question | answer | where |
|---|---|---|
| from the step's own atom or the field's name? | from the cell's own atom: the cell's name is its own spelling (`cell_asked\fill` reads `Names\arena_slot\lookup(arena place)`), and `Writer\state_name\written` writes `state\walk\name` | writer.lm2:1386-1395; graph.lm2:75-87 |
| a path's steps printed one by one? | the path Frame is printed through its head `\` (`mark`, writer.lm2:1635-1645: a cell that is the atom `\`), then the steps as atoms | writer.lm2:1635-1645 (fact for the mark); the path print order not read in full |
| two fields of one owner with the same name | the walk refuses ambiguity (walk.lm2:1958, :2168, :2287, :2990); the scan reads a second declaration as ambiguous (walk.lm2:6100 comment, LMX_semantics.en.md:2118) | fact for the refusal |
| does the Writer ever write `(i)name` on its own? | NOT found: no code builds `(` index text from a field name; the `(i)` form is read by the Reader (reader.lm2:1808-1815, :3936-3960) and kept as a counted step Frame. Whether the Writer prints a counted Frame back as `(i)name` is UNCLEAR (its frame print path was not read) | unclear |

## 5. Pages that already answer part of this

- dev/k3-work/finder/REFERENCE-ATOMS.md (main 0436a64bd): Structure names and how the kernel looks them up (builder.lm2:364, :370, :386, :390).
- dev/k3-work/finder/RECORD-ASKS-TODAY.md (main 1ea47c968): readers of the pointer record and of `owed` / `aimed`.
- Reader comments citing the book: reader.lm2:1808 (`(number)field`, LMX_semantics :849) and :3936 (LMX_grammar :1095); walk.lm2:6100 (ambiguity, LMX_semantics.en.md:2118). Not re-verified in the book here.

## 6. Unclear (not decided)

- unit.lm2 (35 lookup sites): not read.
- How the Writer prints a counted `(i)` Frame back: unclear.
- The exact path print order in the Writer beyond the `\` mark: unclear.
- Whether `state_holder_name_to_ref_lmx` and `state_name_to_ref_lmx` keep any result: not read in full.
