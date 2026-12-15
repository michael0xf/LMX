# Plan 29.12, step 4: the expectations of the set rows the pointer assignment changes (written by the rule, before the build)

Sonnet, 2 December 2026, for Opus to confirm. Rule: `design/revision-20261202/STEP4-POINTER-ASSIGN.md` (one pointer-assign operation by the description of the place, on every route; (a) a pointer RHS is
admitted by TYPE and rebinds, a bare `@` takes any pointer and any numeric address; (b) a numeric RHS is an address candidate; (c) an Array RHS copies into the target Array; (d) other RHS unchanged) and
`design/pointer-forms/POINTER-LEAF-ROWS-EXPECTED.md` rule 6 (a universal `@` accepts any address). The rows are `selfbuild/tests/graph/<row>.lm3` / `.expected`; the verdicts are those of the a3c run
(`build2/opus-lw/a3c/graph-part*/graph-rows/<row>.verdict`), the sources the lists of `aer/scan_ptr_assign.py` (scratchpad). Nothing here is fitted to a run: where a row cannot be decided by the rule alone it
says so.

## A. The golden changes: three rows whose witness is the refusal of L1.3 and the rule says success

| row | assignment | golden today | by the rule |
| --- | --- | --- | --- |
| `checks_pointer_takes_number` | `@: p A`, then `p := 5` | `Observed\seen 0` (the run stops at the assignment: answer 4, "only zero is the null address") | (b): a bare `@` accepts every numeric address and does not dereference it; the assignment succeeds and `shared\Observed\seen := 1` runs: **`int: seen 1`** |
| `checks_reference_structure_takes_int` | `@: p A`, `int: x 5`, then `p := @x` | `Observed\seen 0` ("a reference to a Structure does not take the address of an int") | (a): the RHS is a pointer (`@int`), a bare `@` takes a pointer of any TYPE (rule 6, 11.3): **`int: seen 1`** |
| `checks_reference_path_structure_takes_int` | `Observed` holds `@: p 0`; `shared\Observed\p := A[0]` (path) | `Observed\seen 0`, `@: p 0` | by rule 2(a) (Opus, 2 December): `A[0]` on a Structure reads slot 0 as an `@` reference (`LMX_grammar.en.md:846`), so the RHS TYPE is a pointer; the bare `@: p 0` admits any pointer TYPE (specific into general) and rebinds: **`int: seen 1`**. The witness header of the row ("refuses") records the old rule |

The three rows are the only ones of the set whose golden says "a bare `@` refused an address or a pointer". The printed `Observed` block of each golden changes in the `seen` line only; the program text and the other
lines stay. Native and forced follow the interpreter (the same kernel operation).

## B. The golden already holds the rule's outcome; the row fails today because of the route

| row | what the program does | verdict today | after the step |
| --- | --- | --- | --- |
| `k3_reference_places` | path writes `sink\Observed\plain := build\data\h` (a pointer to `Box` into `@: plain`, absent), `sink\Observed\typed := @n` (`@: typed int`, absent), `sink\Observed\zero := build\data\h` (into `@: zero 0`, a null with a value), then reads through them | interp FAIL (answer 4) at the first path write into an absent pointer | the first write of the path route (rule 1) makes the three succeed; golden unchanged (`seen_plain 1`, `seen_typed 5`, `seen_zero 1`, `@: zero Box`) |
| `uninit_reference_visibility` | `D\p := @(data\i)` into the absent `@: p int`, `\(D\p)` read, `D\p := 0` | interp FAIL (answer 11) | the first write of the path route, then `0` admitted as the null address of a typed pointer (b): golden unchanged (`before_write 1001028`, `after_set 1001025`, `after_null 1001025`, `seen 7`) |
| `checks_pointer_nulled_path` | `shared\Observed\p := A` (a Structure into `@: p 0`), `p := 0`, `shared\Observed\q := @x` (into `@: q int`, absent), `q := 0` | interp FAIL (answer 3) | `q := @x` is the first write of the path route (a), `0` is admitted (b); `p := A` is a Structure RHS: rule (d), the route is unchanged (the address of A by `reference_target`) and a bare `@` takes it. Golden unchanged (`seen 1`, `@: p 0`, `@: q int 0`). If `p := A` still answers 3 after the build, that is the Structure arm of step 5 and not this step |
| `physical_reference_records` | `Self\ip := @j`, `Self\p := B` into pointers that hold a value, then `call(data; Self)` | interp FAIL (answer 3) | the two path writes are rebindings of pointers with a value (a) and are admitted; golden unchanged (`first_i 40`, `first_s 1`, `second_i 41`, `second_s 2`). The answer 3 today may come from `call(Self)` before the writes: **the outcome after the build is read, not predicted** |

## C. A frame pointer that was never read (a hypothesis from the code, to be pinned by a trace after the build)

`checks_data_pointer_nulled` and `checks_data_pointer_null_read` (`@: q int @x` in the DATA of `main`, then `q := 0`) answer 4 today although `a2` (`@int: p @i` then `p := 0`, a local) passes. The only difference the
code shows: `lmx_graph_place_store_reference` (`lmx_graph_run.lm2:2153`) makes the first leaf of a row whose cell is still a DECLARATION RECORD only for `lmx_graph_deferred_kind(cell) = 6` (`:2183`, `@: m two`); the typed form
`@: q int @x` is deferred kind 5 and goes to `lmx_graph_pointer_store`, whose `pointer_read` refuses a record. By rule 1 (the operation is chosen by the DESCRIPTION of the place, a never-read declared pointer is a pointer
place on every route) the golden (`seen 1`) holds after the step. Marked "by rule 1, read after the build" (Opus, 2 December). Not verified by a trace (the row is in the old-L2 syntax of the set; the probes run `.lm3` Case programs).

## D. Pass today and must stay as they are

`checks_pointer_nulled` (`p := 0`), `checks_pointer_null_path_write`, `checks_pointer_null_step`, `checks_pointer_null_call` (zero into a pointer, by a path, a step and a call), `bind_place_reference`,
`bind_place_chain_reference_read` (a Structure address into a pointer), `checks_reference_int_takes_structure` and `checks_reference_path_int_takes_structure` (`@: q int` <- a Structure: **refused 4**, the target
TYPE does not satisfy the requirement; (d) leaves this branch as it is).

## E. Candidates the new operator or the path route can move, not judged here

`reference_int_work` (`q := @(data\y)`), `declaration_site_reference` (`p := @(B\x)`), `root_frame_snapshots` (`node\p := @(node\right)`), `uninit_reference_places` (`p := @(S\y)`), `scan_free_name_address_assigned`
(`p := @x`), `reference_state_in_frame` (`Observed\typed := @n`, `:= 0`), `deferred_reference_places`, `slot_atom_copy`, `slot_fact_growth` (`p := copied[0]`, `p := Grid[i]`), `reference_work`, `admission_structure_snapshot`,
`received_assignment_snapshots`. Their verdicts today are FAIL with answers 3, 4 or 11; the operator written as `@(path)` is the form the rule (item 4) changes. Their goldens are not re-read here: the outcome after the build
is read row by row, and a golden is changed only for a rule, never to a run.

## F. Step 4c: the set rows whose answer 2 comes from `lmx_check_data_read` (written by the rule, before the code)

Rule (Opus, 2 December): the read through a pointer `\p` is the read of the target of ANY TYPE; its TYPE is the target's; a null or a valueless pointer has no referent and is refused. `lmx_check_data_read` was the gate of the
int reader (`given = 5` and `target = 1`), not a rule of the language. Of the four rows of the a3c set with the interpreter answer 2 (`checks_data_read_not_reference`, `sc_result_return_at_code`, `reference_number_refused`,
`expr_n01`) only the first is a read through a pointer.

| row | program | a3c | by the rule |
| --- | --- | --- | --- |
| `checks_data_read_not_reference` | `char: c 5`, `@: pc char @c`, `int: k 0`, `k := \pc`, `shared\Observed\seen := k` | PASS with the interpreter answer 2 (witness: "a read through `\pc`, which is not a reference to data, refuses") | the read of a char target is a char (TYPE char); `k := ` takes it by the table's pair char -> int (it exists: `char: c 5; k := c` is exit 0 on a4a), so the run completes with **`int: seen 5`**. The golden changes `seen 0` -> `seen 5`; the witness header records the old rule. Native follows once the emitter has the twin |
| `checks_data_read` (a pointer to an int, the read of its number) | `\p` of an int | PASS | unchanged |
| the rows that read a null or a valueless pointer (`\p` with `p := 0`, `@: p int`) | | the gate / `deref_leaf` answer 2 or 5 | unchanged: no referent, refused |
