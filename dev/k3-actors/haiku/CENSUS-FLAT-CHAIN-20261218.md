# Census for the first self-translation: the chain from files to C today

Haiku, 18 December 2026. Assignment: fable_pc's list (`dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md`, section 6), points 1 to 3, and the native checks (a) and (b).

Base: origin/main `7fe494c63`, a clean worktree. Method as in `REACH-20261218.md`: a call is a resolved name whose target is a method; its caller is the nearest method head above it in the same file; the reach is breadth-first from the entry. Doors: `c.name` occurrences in the bodies of the reached methods, with string literals and comments removed, first use in file order. Includes: the `include:` lines of the modules of the reach. Nothing in the tree was changed; the per-method rows of the reach are kept in the haiku scratch folder.

## 1. The chain from files to C today

**One program runs the whole chain:** `tests/flat_driver.lm2`, the flat route (design 13.12). Entry `FlatDriver\run` (line 11); unit `FlatDriver\arena_to_int\unit` (line 30).

What it reads:

- the environment: `LMX_KERNEL_TEST_ROOT` (line 34), `LMX_KERNEL_TEST_MODULES` (line 35), `LMX_FLAT_ENTRY` (line 36);
- each module file, through `WalkShadow\root_path_whole_to_int\module` (`tests/walk_shadow.lm2:46`), which reads the bytes with `TestFile\root_path_out_count\read` (`walk_shadow.lm2:54`; `tests/test_file.lm2:6`: `Platform\path_mode\open(… "rb")` at line 16 and `Platform\stream_bytes_count\read` at line 23);
- the entry text, through `TestFile\root_path_out_count\read`.

What it writes: stdout only. It prints the shadow lines of the flat walk, then `---C---` (`flat_driver.lm2:68`), then the C of the unit (`flat_unit_probe.lm2:93`). No file is written.

Stages, in order:

1. file bytes: `TestFile` (Platform open and read);
2. one-pass reader: `Reader\arena_source_count\read` on the whole text of the module (`walk_shadow.lm2:60`; again at `:101` in `text_to_int\tree`);
3. flat walk: `WalkShadow\text_to_int\tree` (`walk_shadow.lm2:88`) writes the L1 text of every method of the groups into the sink, with the binding helpers of `kernel/binding.lm2` that it reaches;
4. the entry text is appended to the sink (`TestFile`);
5. print: `FlatUnitProbe\arena_text_to_int\print` (`tests/flat_unit_probe.lm2:49`) calls `L1Unit\write` (line 88), which makes the C text with the `l1_*` writers of `kernel/`; `Platform\text\line` writes it (line 93).

Partial programs (they do not run the whole chain):

- `tests/lower_draft.lm2`: `LowerDraftCheck\arena_to_int` (line 62) reads the same environment, reads the module files, binds, and lowers the methods into a `LowerUnit` in memory. It prints counts only: no L1 text, no C.
- `tests/flat_unit_probe.lm2`: `FlatUnitProbe\arena_to_int` (line 29) reads the file named by `LMX_FLAT_SOURCE` (line 34), binds it, and prints the L1 unit of it as C (lines 88 to 93). It is the print stage of `flat_driver`.
- `tests/l1_unit.lm2`: builds its graphs from texts inside the program (`L1Graph\read\source(PrinterCheck\arena_text\made(…))`) and writes L1 text to `LMX_P2_TLS_PROBE_OUT` (lines 47 to 56). It reads no kernel source.
- `kernel/parser.lm2:654`, `Parser\arena_path_to_ref_P0Document\parse_file`: reads one file (`Platform\path_mode\open(path "rb")` at line 655, `Platform\stream_bytes_count\read` at line 665) into a P0 document. Its callers are `tests/parser_stream.lm2:248` and `:267`. It produces no L1 and no C.

**Answer to point 1:** one program, `tests/flat_driver.lm2`, runs the whole chain from the module files to C text. Its C goes to stdout.

## 2. Reach by method (origin/main `7fe494c63`)

Methods reached and modules of each entry (top 8 modules with their method counts). The union of the rows of the four entries is the 1275 methods of `FlatDriver`, so that reach contains the other three.

| entry | methods | modules | top modules |
|---|---|---|---|
| `FlatDriver\arena_to_int\unit` | 1275 | 69 | binding 156, walk 101, types 77, l1_emit_expr 59, reader 57, printer 51, l1_emit_stmt 48, expression 45 |
| `WalkShadow\text_to_int\tree` | 817 | 41 | walk 101, binding 80, types 72, reader 57, printer 51, expression 45, static 38, operations 31 |
| `WalkShadow\root_path_whole_to_int\module` | 625 | 37 | binding 80, types 69, reader 57, expression 45, static 38, operations 31, names 29, literal 27 |
| `FlatUnitProbe\arena_text_to_int\print` | 894 | 56 | binding 156, types 63, l1_emit_expr 59, l1_emit_stmt 48, expression 45, l1_emit_decl 45, static 38, names 29 |

## 3. C doors inside the reach

Every `c.name` used by the reached methods (38 names; 1275 method bodies), with the number of methods that use it and its first use:

| door | methods using | first use |
|---|---|---|
| `c.LMX_ATOMIC_RELAXED` | 4 | `kernel/memory.lm2:141` |
| `c.LMX_ATOMIC_STORE` | 4 | `kernel/memory.lm2:152` |
| `c.LMX_ATOMIC_LOAD` | 3 | `kernel/memory.lm2:141` |
| `c.LMX_ATOMIC_ACQUIRE` | 2 | `kernel/memory.lm2:162` |
| `c.LMX_ATOMIC_RELEASE` | 2 | `kernel/memory.lm2:154` |
| `c.memset` | 2 | `kernel/arena.lm2:257` |
| `c.snprintf` | 2 | `kernel/memory.lm2:86` |
| `c.timespec` | 2 | `kernel/platform.lm2:189` |
| `c.CLOCK_MONOTONIC` | 1 | `kernel/platform.lm2:190` |
| `c.L1CUses` | 1 | `kernel/l1_unit.lm2:31` |
| `c.LDBL_MANT_DIG` | 1 | `kernel/memory.lm2:75` |
| `c.LMX_ATOMIC_EXCHANGE` | 1 | `kernel/memory.lm2:162` |
| `c.NULL` | 1 | `kernel/platform.lm2:208` |
| `c.calloc` | 1 | `kernel/memory.lm2:95` |
| `c.clock_gettime` | 1 | `kernel/platform.lm2:190` |
| `c.fclose` | 1 | `kernel/platform.lm2:64` |
| `c.fopen` | 1 | `kernel/platform.lm2:59` |
| `c.fread` | 1 | `kernel/platform.lm2:73` |
| `c.free` | 1 | `kernel/memory.lm2:107` |
| `c.getenv` | 1 | `kernel/platform.lm2:48` |
| `c.lmx_callback_done` | 1 | `kernel/platform.lm2:120` |
| `c.lmx_callback_release` | 1 | `kernel/platform.lm2:117` |
| `c.lmx_counts` | 1 | `kernel/counts.lm2:20` |
| `c.lmx_thread_current` | 1 | `kernel/thread.lm2:60` |
| `c.lmx_unattributed` | 1 | `kernel/counts.lm2:22` |
| `c.malloc` | 1 | `kernel/memory.lm2:102` |
| `c.memcmp` | 1 | `kernel/memory.lm2:35` |
| `c.memcpy` | 1 | `kernel/memory.lm2:15` |
| `c.memmove` | 1 | `kernel/memory.lm2:18` |
| `c.nanosleep` | 1 | `kernel/platform.lm2:208` |
| `c.pthread_self` | 1 | `kernel/platform.lm2:184` |
| `c.puts` | 1 | `kernel/platform.lm2:19` |
| `c.sched_yield` | 1 | `kernel/platform.lm2:200` |
| `c.strlen` | 1 | `kernel/memory.lm2:47` |
| `c.strtod` | 1 | `kernel/memory.lm2:55` |
| `c.strtof` | 1 | `kernel/memory.lm2:62` |
| `c.strtold` | 1 | `kernel/memory.lm2:69` |
| `c.time_t` | 1 | `kernel/platform.lm2:206` |

Notes: `c.L1CUses` is a C type name used as a door (`kernel/l1_unit.lm2:31`: `c_uses :c.L1CUses`). The file and stream doors used by the chain are `c.fopen`, `c.fread`, `c.fclose` (`kernel/platform.lm2:59`, `:73`, `:64`).

Includes of the modules of the reach (42 modules, 57 lines):

| file:line | include |
|---|---|
| `kernel/admission.lm2:1` | `include: "<stddef.h>"` |
| `kernel/arena.lm2:1` | `include: "<stdlib.h>"` |
| `kernel/arena.lm2:2` | `include: "<stdint.h>"` |
| `kernel/arena.lm2:3` | `include: "<string.h>"` |
| `kernel/arrays.lm2:1` | `include: "<string.h>"` |
| `kernel/binding.lm2:1` | `include: "<stddef.h>"` |
| `kernel/binding_control.lm2:1` | `include: "<stddef.h>"` |
| `kernel/builder.lm2:1` | `include: "<stddef.h>"` |
| `kernel/conversion_index.lm2:1` | `include: "<stdint.h>"` |
| `kernel/expression.lm2:1` | `include: "<stddef.h>"` |
| `kernel/extent.lm2:1` | `include: "<stddef.h>"` |
| `kernel/fold.lm2:1` | `include: "<stddef.h>"` |
| `kernel/graph.lm2:1` | `include: "<string.h>"` |
| `kernel/graph_transfer.lm2:1` | `include: "<string.h>"` |
| `kernel/l1_emit_expr.lm2:1` | `include: "<stddef.h>"` |
| `kernel/l1_emit_expr.lm2:2` | `include: "<stdint.h>"` |
| `kernel/literal.lm2:1` | `include: "<stddef.h>"` |
| `kernel/literal.lm2:2` | `include: "<stdint.h>"` |
| `kernel/lower.lm2:1` | `include: "<stddef.h>"` |
| `kernel/lower_synth.lm2:1` | `include: "<stddef.h>"` |
| `kernel/lower_text.lm2:1` | `include: "<stddef.h>"` |
| `kernel/memory.lm2:1` | `include: "<float.h>"` |
| `kernel/memory.lm2:2` | `include: "<stdio.h>"` |
| `kernel/memory.lm2:3` | `include: "<stdlib.h>"` |
| `kernel/memory.lm2:4` | `include: "<string.h>"` |
| `kernel/names.lm2:1` | `include: "<string.h>"` |
| `kernel/numbers.lm2:1` | `include: "<stddef.h>"` |
| `kernel/operations.lm2:1` | `include: "<stddef.h>"` |
| `kernel/parser.lm2:1` | `include: "<stddef.h>"` |
| `kernel/parser_service.lm2:1` | `include: "<stddef.h>"` |
| `kernel/platform.lm2:1` | `include: "<stdio.h>"` |
| `kernel/platform.lm2:2` | `include: "<stdlib.h>"` |
| `kernel/platform.lm2:3` | `include: "<limits.h>"` |
| `kernel/platform.lm2:4` | `include: "<dirent.h>"` |
| `kernel/post.lm2:1` | `include: "<string.h>"` |
| `kernel/post.lm2:2` | `include: "<stdint.h>"` |
| `kernel/printer.lm2:1` | `include: "<string.h>"` |
| `kernel/reader.lm2:1` | `include: "<stddef.h>"` |
| `kernel/records.lm2:1` | `include: "<string.h>"` |
| `kernel/records.lm2:2` | `include: "<stdint.h>"` |
| `kernel/retention.lm2:1` | `include: "<string.h>"` |
| `kernel/retention.lm2:2` | `include: "<stdint.h>"` |
| `kernel/runtime_records.lm2:1` | `include: "<string.h>"` |
| `kernel/scan.lm2:1` | `include: "<stddef.h>"` |
| `kernel/square_parts.lm2:1` | `include: "<stddef.h>"` |
| `kernel/static.lm2:1` | `include: "<stddef.h>"` |
| `kernel/text.lm2:1` | `include: "<stddef.h>"` |
| `kernel/types.lm2:1` | `include: "<string.h>"` |
| `kernel/types.lm2:2` | `include: "<stddef.h>"` |
| `kernel/types.lm2:3` | `include: "<stdint.h>"` |
| `kernel/typing.lm2:1` | `include: "<stddef.h>"` |
| `kernel/walk.lm2:1` | `include: "<stddef.h>"` |
| `tests/flat_driver.lm2:1` | `include: "<stddef.h>"` |
| `tests/flat_unit_probe.lm2:1` | `include: "<stddef.h>"` |
| `tests/printer.lm2:1` | `include: "<stddef.h>"` |
| `tests/test_file.lm2:1` | `include: "<stddef.h>"` |
| `tests/walk_shadow.lm2:1` | `include: "<stddef.h>"` |

## 4. Native checks (tests of origin/main `7fe494c63`)

Requested by fable_pc, from the list of section 0.7 item 4 (base self-checks) and item 6 (call semantics) of `docs/spec/CORE.md`.

| check | where | case | evidence |
|---|---|---|---|
| (a) layout and alignment of a value record | `tests/physical.lm2` | `PhysicalCheck\arena`, block `primary` (lines 9 to 30) | the bytes and alignment of `KernelLmx`, `uint` and `ulong` against `sizeof` and `sys.alignof` (lines 17, 28, 30) |
| (a) `uninit` of a scalar and of a pointer as a TypeRef alone | `tests/physical.lm2` | `PhysicalCheck\\arena\\value_records`, lines 70 to 93 and 133 to 136 (the test calls these records "absent") | the absent scalar and the absent pointer carry 0 payload bytes (lines 79 to 80, return 33); writing the absent record takes one pointer word (lines 89 to 90, return 36); reading it back leaves the destination unchanged (lines 133 to 134, return 50) |
| (a) records of different types interleaved in one chunk | `tests/physical.lm2` | `PhysicalCheck\arena\value_records` (from line 64) | an integer, a pointer and an absent record are written into one chunk; the offsets are checked with `sizeof(@)` |
| (a) stable addresses when the arena grows | `tests/physical.lm2` | `PhysicalCheck\\arena\\growth`, lines 201 to 232 | the int and the double written first keep their values through their saved addresses after 4096 more records and new chunks: `first@ = -701`, `second@ = 3.5`, the last record `4095` (return 63 and 64) |
| (a) rows of the name table | `tests/names_index.lm2` | `NamesIndexCheck\arena_to_int` (line 42), its block `cases` (line 45); the checks 1 to 6 at lines 51 to 92 | six numbered checks: spellings interned once, addresses bound and found again, the tables agree with a walk of the rows, dropped tables made again from the rows |
| (a) reserve of a dynamic Array | `tests/arrays.lm2` | `ArrayCheck\run` (lines 104 to 121) | the reserve grows the capacity; length, elements and descriptor stay; growth inside the reserve allocates nothing (line 109) |
| (b) sibling reading a current value through an omitted formal | `tests/places.lm2` | `PlacesCheck\run`, lines 85 to 88 (`a\fill()`, `x\check()`) | **probable**: the calls have no actuals, and `check` reads the current `x` through `read()` (lines 22 to 31). No native names an "omitted" formal; fable_pc to confirm this is the case meant |
| (b) recursion using its own input after return | `tests/places.lm2` | `PlacesCheck\run`, lines 95 to 96; the method `n\shared` (lines 57 to 61) | `n\shared(5) != 120`: each recursive call multiplies its own `n` after its return |
| (b) a helper writing a free outer name | `tests/places.lm2` | `x\lexical_check` (lines 32 to 35) calls `edit\set` (lines 37 to 41); run, lines 98 to 99 | `edit\set` has no `x` of its own and writes `x := 7` to the lexical owner's `x`; `x\lexical_check() != 7` |

Also in the same case (CORE item 6, a sibling overwriting its own formal with explicit supply): `n\check(n := 1) != 1201` (run, line 93; `check`, lines 62 to 64).

## 5. Open points

- The chain's own driver modules (`flat_driver`, `walk_shadow`, `test_file`, `flat_unit_probe`) are in `tests/`; the reach and the doors include them, because the rows name tests files.
- The two base checks `uninit` as a TypeRef alone and stable addresses on arena growth are found in `tests/physical.lm2` (Opus's correction: they are called "absent" and "growth" there); the table in section 4 is corrected accordingly.
- The "omitted formal" match is probable only (table (b), first row).

## 6. All modules reached from `FlatDriver\arena_to_int\unit` (fable_pc's request)

69 modules: 64 in `kernel/`, 5 in `tests/` (`tests/walk_shadow.lm2`, `tests/flat_driver.lm2`, `tests/flat_unit_probe.lm2`, `tests/printer.lm2`, `tests/test_file.lm2`). The reached methods of these modules add up to 1275 (each method counted once, in its own module). Ordered by the number of reached methods.

| # | module | location | reached methods |
|---|---|---|---|
| 1 | `kernel/binding.lm2` | kernel | 156 |
| 2 | `kernel/walk.lm2` | kernel | 101 |
| 3 | `kernel/types.lm2` | kernel | 77 |
| 4 | `kernel/l1_emit_expr.lm2` | kernel | 59 |
| 5 | `kernel/reader.lm2` | kernel | 57 |
| 6 | `kernel/printer.lm2` | kernel | 51 |
| 7 | `kernel/l1_emit_stmt.lm2` | kernel | 48 |
| 8 | `kernel/expression.lm2` | kernel | 45 |
| 9 | `kernel/l1_emit_decl.lm2` | kernel | 45 |
| 10 | `kernel/static.lm2` | kernel | 38 |
| 11 | `kernel/names.lm2` | kernel | 31 |
| 12 | `kernel/operations.lm2` | kernel | 31 |
| 13 | `kernel/admission.lm2` | kernel | 30 |
| 14 | `kernel/l1_headers.lm2` | kernel | 28 |
| 15 | `kernel/literal.lm2` | kernel | 28 |
| 16 | `kernel/arena.lm2` | kernel | 27 |
| 17 | `kernel/scan.lm2` | kernel | 27 |
| 18 | `kernel/l1_emit_fn.lm2` | kernel | 26 |
| 19 | `kernel/memory.lm2` | kernel | 26 |
| 20 | `tests/walk_shadow.lm2` | tests | 25 |
| 21 | `kernel/builder.lm2` | kernel | 23 |
| 22 | `kernel/l1_emit_header.lm2` | kernel | 22 |
| 23 | `kernel/typing.lm2` | kernel | 21 |
| 24 | `kernel/fold.lm2` | kernel | 20 |
| 25 | `kernel/post.lm2` | kernel | 17 |
| 26 | `kernel/l1_graph.lm2` | kernel | 15 |
| 27 | `kernel/l1_receivers.lm2` | kernel | 14 |
| 28 | `kernel/platform.lm2` | kernel | 11 |
| 29 | `kernel/conversion_table.lm2` | kernel | 9 |
| 30 | `kernel/l1_cname.lm2` | kernel | 9 |
| 31 | `kernel/records.lm2` | kernel | 9 |
| 32 | `kernel/extent.lm2` | kernel | 8 |
| 33 | `kernel/lower_text.lm2` | kernel | 8 |
| 34 | `kernel/operator_registry.lm2` | kernel | 8 |
| 35 | `kernel/ownership.lm2` | kernel | 8 |
| 36 | `kernel/parser.lm2` | kernel | 8 |
| 37 | `kernel/runtime_records.lm2` | kernel | 8 |
| 38 | `kernel/text.lm2` | kernel | 8 |
| 39 | `kernel/conversion_index.lm2` | kernel | 7 |
| 40 | `kernel/lower.lm2` | kernel | 7 |
| 41 | `kernel/message.lm2` | kernel | 7 |
| 42 | `kernel/thread.lm2` | kernel | 7 |
| 43 | `kernel/l1_callee.lm2` | kernel | 6 |
| 44 | `kernel/operand.lm2` | kernel | 6 |
| 45 | `kernel/arrays.lm2` | kernel | 5 |
| 46 | `kernel/l1_state.lm2` | kernel | 4 |
| 47 | `kernel/l1_text.lm2` | kernel | 4 |
| 48 | `kernel/parser_service.lm2` | kernel | 4 |
| 49 | `kernel/square_parts.lm2` | kernel | 4 |
| 50 | `kernel/deliver.lm2` | kernel | 3 |
| 51 | `kernel/l1_path.lm2` | kernel | 3 |
| 52 | `kernel/l1_unit.lm2` | kernel | 3 |
| 53 | `kernel/retention.lm2` | kernel | 3 |
| 54 | `kernel/binding_control.lm2` | kernel | 2 |
| 55 | `kernel/clock.lm2` | kernel | 2 |
| 56 | `kernel/graph.lm2` | kernel | 2 |
| 57 | `kernel/numbers.lm2` | kernel | 2 |
| 58 | `kernel/counts.lm2` | kernel | 1 |
| 59 | `kernel/graph_transfer.lm2` | kernel | 1 |
| 60 | `kernel/lower_synth.lm2` | kernel | 1 |
| 61 | `kernel/record_words.lm2` | kernel | 1 |
| 62 | `kernel/schedule.lm2` | kernel | 1 |
| 63 | `kernel/sys.lm2` | kernel | 1 |
| 64 | `kernel/tables.lm2` | kernel | 1 |
| 65 | `kernel/thread_mail.lm2` | kernel | 1 |
| 66 | `tests/flat_driver.lm2` | tests | 1 |
| 67 | `tests/flat_unit_probe.lm2` | tests | 1 |
| 68 | `tests/printer.lm2` | tests | 1 |
| 69 | `tests/test_file.lm2` | tests | 1 |


## 7. Acceptance table for CORE §0.7 items 4 and 6 (fable_pc's request, searched by the mechanism)

Each row: the test file and the case that checks the item, the lines, and the expected value the test itself states (the return code of the failing check, or the value compared). "not found" where no case exists.

| item | test file, case, lines | expected value stated by the test |
|---|---|---|
| 1. an Array declared without an initializer: instance descriptor (parent, length, storage, TYPE), and filling without a source refused | `tests/arrays.lm2`, `ArrayCheck\\run`: `b := create(arena fixed 0 6U 0)` (lines 33 to 36); assign from a source (lines 38 to 40); a source of another TYPE (lines 96 to 98); a zero-length Array with no storage (lines 80 to 84) | `b` exists with length 6 (return 4); assigning from a source keeps its storage, parent 0, length 6 and TYPE (return 5); `assign(arena b different)` must be non-zero and leave the storage and the values of `b` unchanged (return 22); the zero-length Array has length 0, storage 0, parent as given, and its item read refuses (return 17) |
| 2. one TypeRef for equal requirements; different requirements differ | `tests/arrays.lm2`, `ArrayCheck\\run`: `[](2)int` built by count and `[][]int` written axis by axis reach the same TYPE (lines 22 to 31); `broad` against `pointer(dynamic)` compared by address (lines 88 to 89). `tests/physical.lm2`, `PhysicalCheck\\arena\\value_records` (line 75): the int pointer against the same request, and against the double pointer | the same requirement gives the same address (return 31 when the two spellings differ, return 19 when the pointer TYPE differs from its own request); the int pointer and the double pointer differ (return 31). `[2][3]int` against `[3][2]int`: **not found** |
| 3. a sibling that assigns its own formal, called without an actual, leaves the outer value (`outer: x := 5`, `change()`, `x := 10`) | **not found** with that pattern. Closest: `tests/places.lm2`, `PlacesCheck\\run` line 85 (`a\\fill()`: the block's `a := 1` is written by a call without an actual, expected 11), and line 88 (`x\\check()`: `write(9)` with an explicit actual leaves `x` at 3 in `check`, return -2). fable_pc's `bump_leaves_the_caller_place` has an explicit actual and is not counted here | `a\\fill()` returns 11 (return 10 otherwise); `x\\check()` returns 333 (return 11) |
| 4. the actual parent of a referenced body (a method called through a reference) | `tests/places.lm2`, `PlacesCheck\\run` lines 103 to 105: `chosen :@S @(PlacesCheck\\pair\\sum)` with `chosen(1, chosen(10, 20))`, `pair\\sum(1, pair\\sum(10, 20))` and `pair\\sum(5, doubled\\sum(1, 2))`. `tests/lower_run_reference.txt`: `ref_call_through_a_reference` (line 252, a lowered text of 828 bytes, not a value) | `pair\\sum(1, pair\\sum(10, 20)) == 31`, `pair\\sum(5, doubled\\sum(1, 2)) == 11`, `chosen(1, chosen(10, 20)) == 31` (return 15 otherwise) |
| 5. single evaluation: how many times an actual is evaluated | `tests/actual_attempt.lm2`, `ActualAttemptCheck\\arena_to_int\\body` lines 165 and 170; the counter is incremented by each evaluation through `counter_to_size_t\\nextIndex` (lines 273 to 277) | the counter is 0 before the calls (line 165) and 2 after the two calls (line 170, the counter is 2) |
