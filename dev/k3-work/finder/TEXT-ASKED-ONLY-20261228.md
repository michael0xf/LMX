# TEXT-ASKED-ONLY-20261228 (finder, for speed; for 231)

Release commit 96304a03b, lmx-dev/kernel-3/kernel/*.lm2. Read-only (git show, git grep).
Scope: the 36 call sites of the three text writers named by speed: `Writer\arena_structure\text` (8), `WalkText\arena_slot_to_lmx\item` (20), `Walk\state_slot_at_to_ref_lmx\written` (8).
Verdict column: **only asked** = the text is compared (null, length, first byte) and not put into the output or kept; **output** = it reaches LowerOut or a name, a return or a stored field; **not decided** = only the two lines after the call were read, the later use was not traced.
Question to the cell (last column): could the same question be asked of the cell (a word, a kind, a field) without writing the text.

| method (group\method, if known) | file:line | what is written | what is asked (next lines) | verdict | question to the cell |
|---|---|---|---|---|---|
| Walk\state_slot_at_to_ref_lmx\written (walk.lm2:1259) | walk.lm2:1259 | the text of the slot's typed part | `length(typed) != 1U` and first byte `'@'` | only asked | kind of the TYPE cell: is it a pointer (`@`) — a word of the cell |
| (walk.lm2:4045) | walk.lm2:4045 | `Builder\arena_word_to_ref_char\text(typed)` | first byte `'@'` with `length(typed) > 1U` | only asked | pointer kind of the word |
| (walk.lm2:28641) | walk.lm2:28641 | `Builder\arena_word_to_ref_char\text(arena typed)` | `length(typed)=1U` and first byte `'@'` | only asked | pointer kind of the word |
| (walk.lm2:36861) | walk.lm2:36861 | same writer | `told != 0 && length(typed)=1U && first byte '@'` | only asked | pointer kind of the word |
| (walk.lm2:36907) | walk.lm2:36907 | same writer | `length(typed)!=1U || first byte != '@'` | only asked | pointer kind of the word |
| WalkText\arena_slot_to_lmx\item (unit_declarations.lm2:185) | unit_declarations.lm2:185 | `c_whole` text of a C cell | `c_whole = 0` → return 2 | only asked (null) | the cell's kind (is there a C form) |
| WalkText\arena_slot_to_lmx\item (unit_declarations.lm2:25) | unit_declarations.lm2:25 | `spelled` | `spelled = 0` → return 1 | only asked (null) | the cell's kind |
| WalkText\arena_slot_to_lmx\item (unit_declarations.lm2:119) | unit_declarations.lm2:119 | `written` | `written = 0` → return 1 | only asked (null) | the cell's kind |
| WalkText\arena_slot_to_lmx\item (unit_declarations.lm2:158) | unit_declarations.lm2:158 | `spelled` | `spelled = 0` → return 1 | only asked (null) | the cell's kind |
| WalkText\arena_slot_to_lmx\item (unit_declarations.lm2:466) | unit_declarations.lm2:466 | `spelled` | `LowerOut\text_lmx_to_int\add(out spelled)` | output | — |
| WalkText\arena_slot_to_lmx\item (catalogue.lm2:575) | catalogue.lm2:575 | `type` | `type = 0 || length(type) = 0U` | only asked (null, length) | the cell's word count |
| WalkText\arena_slot_to_lmx\item (catalogue.lm2:560) | catalogue.lm2:560 | `type` of a cell | used to pick `Printer\arena_slot_to_ref_byte\recorded` | not decided | — |
| WalkText\arena_slot_to_lmx\item (builder.lm2:1112) | builder.lm2:1112 | `spelled` | `spelled = 0` → return 0 | not decided (only null seen) | the cell's kind |
| WalkText\arena_slot_to_lmx\item (door.lm2:599) | door.lm2:599 | `Writer\arena_structure\text(arena graph)` as `body` | `body = 0` → return 0 | not decided | — |
| WalkText\arena_slot_to_lmx\item (walk.lm2:11494) | walk.lm2:11494 | `spelled` | `spelled = 0` → note record_text | not decided (refusal on null) | the cell's kind |
| WalkText\arena_slot_to_lmx\item (walk.lm2:12560) | walk.lm2:12560 | `whole` | `whole != 0 && length(whole) != 0U` → spaces + text | output (indent) | — |
| WalkText\arena_slot_to_lmx\item (walk.lm2:31640) | walk.lm2:31640 | `shown` | `L1Text\ctype\of(shown…) != 0` then `Names\arena_bytes_count\intern(shown)` | output (into a name) | — |
| WalkText\arena_slot_to_lmx\item (walk.lm2:31698) | walk.lm2:31698 | `shown` | `LowerOut\text_lmx_to_int\add(text shown)` | output | — |
| WalkText\arena_slot_to_lmx\item (walk.lm2:31673) | walk.lm2:31673 | `digits` | `digits = 0` → return 2 | only asked (null) | the cell's kind |
| WalkText\arena_slot_to_lmx\item (walk.lm2:2266) | walk.lm2:2266 | `named_digits` | `return: named_digits` | output (returned) | — |
| WalkText\arena_slot_to_lmx\item (walk.lm2:6532–6533) | walk.lm2:6532–6533 | text at `at` | `return:` of it | output (returned) | — |
| WalkText\arena_slot_to_lmx\item (unit.lm2:359/379) | unit.lm2:359, 379 | `spelled_line`, `block_spelled` | `!= 0` → bytes | not decided | — |
| WalkText\arena_slot_to_lmx\item (unit.lm2:638) | unit.lm2:638 | `spelled` | `length(spelled) >= 11U` → bytes | not decided | the cell's length |
| WalkText\arena_slot_to_lmx\item (splice? / walk_text.lm2:218) | walk_text.lm2:218 | `literal` | `literal = 0` → return 1 | not decided (null) | the cell's kind |
| WalkText\arena_slot_to_lmx\item (walk.lm2:13125 path) | walk.lm2:13125 | `Printer\arena_record_part_to_ref_lmx\text` (other writer) | assigned to header_given | not decided | — |
| Writer\arena_structure\text (door.lm2:599) | door.lm2:599 | body text | `body = 0` | not decided | — |
| Writer\arena_structure\text (splice.lm2:259) | splice.lm2:259 | `rest` | `rest = 0` | not decided | — |
| Writer\arena_structure\text (splice.lm2:405) | splice.lm2:405 | `written` | `compared_text@ := written` (kept, for the asker) | output (kept) | — |
| Writer\arena_structure\text (unit.lm2:1059) | unit.lm2:1059 | `r0shown` | `if r0shown = 0` → intern a default | not decided (null → default) | — |
| Writer\arena_structure\text (unit.lm2:2422) | unit.lm2:2422 | `return:` of text | returned | output | — |
| Writer\arena_structure\text (unit.lm2:2938) | unit.lm2:2938 | `shown` | `if shown = 0` → intern default | not decided (null → default) | — |
| Writer\arena_structure\text (unit.lm2:3096) | unit.lm2:3096 | `shown` | same | not decided | — |
| Writer\arena_structure\text (walk_text.lm2:22) | walk_text.lm2:22 | `made` | `return:` | output | — |

Summary of this table (only the rows read): the **only asked** group is the first-byte and length tests on the TYPE word (`walk.lm2:1259, 4045, 28641, 36861, 36907`) and the null tests in `unit_declarations.lm2` (25, 119, 158, 185), `catalogue.lm2:575`, `walk.lm2:31673`. For these a word or kind of the cell can answer the same question (pointer kind of the TYPE word; C form of the cell). Rows marked **not decided** were not traced past the next two lines; they need the later use.
