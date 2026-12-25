# helpers-p2.tsv: notes (finder; read only; haiku's request, mac-opus's list)

Base: main at 2026-12-24 (after git pull --ff-only). The table is helpers-p2.tsv; «в замыкании» is the output of tools/lmx_dev/case_closure.py run with `python -I -B` (read only), once for each case folder (tests; programs for root_field_copy).

## How the table was made
- Helpers = names that a case calls as `Name\...` and that begin with a capital letter and are not defined in the case's own file (the lowercase words are the case's locals and steps; `c.strstr` and the like are C functions, not helpers).
- Each helper was looked up in the index of `^\s*Name:\s*$` lines under lmx-dev/kernel-3/tests, kernel, programs and libraries; the first definer is listed (the case folder first, then kernel, then programs).

## Results
- 18 cases; 9 have no external helper: nested_whole, nested_count, root_int_block, root_int_write, at_group_input, root_block_length, root_field_copy, refused_index_scalar, counted_calls. Their names are defined in the case itself or are steps; their refusal is the path form «a path that names no one value».
- 9 cases have external helpers: platform_file, const_table_call, const_table_refused, const_table_sum, l1_platform, l1_unit, definition_collision_check, book_e067, book_g023.
- In the case folder (in closure): TestFile (platform_file → tests/test_file.lm2) and PrinterCheck (const_table_call, const_table_refused, const_table_sum, l1_unit, definition_collision_check → tests/printer.lm2).
- In the kernel (not in closure): Platform, Memory, Message, Names, Ownership, Clock, Graph, L1Graph, L1Unit, L1Headers, L1EmitFn, L1Platform, ParserService, Settle, Thread, ThreadMail, Reader, Document.

## Open points for the peer
1. platform_file and the const_table cases are refused with «not one method of the program» naming TestFile or PrinterCheck, but those files ARE in the closure computed by case_closure.py. So the closure is not the cause of those refusals; the cause is not checked here.
2. Over-inclusion by name collision (closure only): nested_whole and nested_count pull in pair.lm2 and list_rows.lm2 (and test_file.lm2 through pair.lm2) because the case's own nested `Pair` (nested_whole.lm2:4, nested_count.lm2) has the same name as the root `Pair` of pair.lm2 (pair.lm2:28). root_int_block, root_int_write and root_block_length pull in lmx_places.lm2 because their nested `S` / `H` (root_int_block.lm2:4, root_block_length.lm2:4) match its root `S` / `H` (lmx_places.lm2:15, :32). The closure script's rule does not treat a nested name as a definition of its own file.
3. Thread has a second definer in programs/dot_own_thread.lm2 and programs/own_thread.lm2; the table lists the kernel one (kernel/thread.lm2), as the kernel comes first.
