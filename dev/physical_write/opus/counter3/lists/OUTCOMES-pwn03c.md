# The counter pwn03c of the second physical-write design: the outcome of every row by the rule

Opus, 30 November 2026. The design is `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE-2.md`, draft 4 with the debt of
9.18 (`1f06ed9a1`), accepted by Fable for the counter (9.16–9.18). The counter tree is
`dev/physical_write/opus/counter3/tree` (`make_pw_counter3.py`, `ee15131af`; hashes in
`build2/opus-s2/pwn03c-tree.txt`). The run is `build2/opus-s2/pwn03c` (`chain15.out`, 10:15–10:57): the build, the
four parts of the graph set and the kernel self-tests, every step 0. The first two runs stopped at the build on defects
of the counter text (`pwn03`: a local named `immutable`; `pwn03b`: a missing `---`); their receipts are kept.

The counter changed nothing: the four parts give 167 + 166 + 166 + 166 = 665 verdicts, equal to s1k04 byte for byte;
the kernel self-tests are 17 rows, 0 failures. The raw list is `counter3-lists-pwn03c.tsv` (10 sources).

## 1. What printed and what did not

| line | sources |
| --- | --- |
| `PW3-CONTRACT path` | `received_assignment_snapshots` (interp, forced, native); `received_structure_values` (interp, forced) |
| `PW3-CONTRACT name` | `received_structure_values` (interp, forced) |
| `PW3-EMIT-CONTRACT index` | `received_structure_values` (native): `Slots[0] := (int: p touch())` |
| `PW3-BARRIER slot index` | self-test `graph_fn_data_typed` (forced, native; root 0 and 1) |
| `PW3-BARRIER scalar` | self-test `graph_scalar_working` (forced, native; root 0 and 1) |
| `PW3-IMMUTABLE 0 -40 0` | self-test `graph_scalar_working`, the same writes: route 0, type -40 (`0 - LMX_TYPE_FOREIGN`, `:428`), d 0 |

Printed nowhere: `PW3-CONTRACT index`, `PW3-BARRIER slot path`, `PW3-EMIT-CONTRACT name|path`, `PW3-IMMUTABLE` with
d 1 or in a graph row. So:
- no graph row reaches either barrier (2.1, 2.2): only the two self-tests do;
- no graph row writes by path into an immutable place (2.4): the kind by the base type changes no row;
- the emitter never emits a kind-6 write of a written group: every such write of the set is the kernel's, in all three
  modes;
- the index form reads a group once, in native at translation; it stays as on base.

## 2. Graph rows: two change, both stay FAIL with another verdict

**`received_assignment_snapshots`** (FAIL today, the run answers 0). `node\held := (k)` in `literal()`, `held` is
`@: held ()` (kind 6), k is 8 (`change()` of literal's DATA wrote it).
- Contract 0: `lmx_graph_eval_value` of `(k)`: `lmx_graph_group_expression` gives 1 (one unnamed word), the group's one
  field is read, `lmx_graph_operand_read` gives k's int cell.
- `lmx_graph_store_path_reference` (kind 6): `lmx_graph_reference_payload` takes the int 8 as the address 8
  (`lmx_graph_reference_target`), `lmx_check_reference(6, 0)` answers 4: the satisfies comparison of the checked level.
- `Literal()` answers 4 at the write; `int: structural Literal()` stops the run with 4 in interp, forced and native (the
  native mode printed the kernel's line: the write is the kernel's there too). `held_n`, `outside`, `changes` are not
  reached.

**`received_structure_values`** (FAIL today, 5). In `Own()`: `seen := length(held)`, then the bare
`held := (int: q touch())`, `held` is `@: held (int: p touch())` (kind 6).
- Contract 0: `lmx_graph_group_expression` of `(int: q touch())` gives 1: its one field is a declaration Frame named by
  its receiver `int`, a word of the language (`lmx_graph_language_receiver`). The group's field is read:
  `lmx_graph_eval_value` of a Frame named `int` answers 2 (`lmx_graph_language_word`, `lmx_graph_run.lm2:8717`).
- `Own()` answers 2 at the bare write, in interp and forced; `data\held := (missing_path)` is not reached. Native
  printed no kernel line for this row: its part of the verdict is the base's.
- The norm does not say what a written declaration gives in the Expression position (Fable 9.14: written declarations
  are classified by their own roles); 2 is the kernel's answer for a form it does not evaluate. The row's program goes
  to the test migration with its expectation (design, section 3).

Every other verdict file equals the base: 663 rows.

## 3. Kernel self-tests

| self-test | line | today | by the design |
| --- | --- | --- | --- |
| `graph_fn_data_typed` | `:368` | `lmx_graph_index_write` into the immutable node `protected_node` refused | 0; slot 0 holds `target`; the native entry `fd_callback` stays |
| `graph_scalar_working` | `:437` | `Protected` (`data\x := data\y` over `immutable_data`) answers 4 | 0; slot 0 a fresh cell of type -40 with y's value; `immutable_x`, its bytes and context `before`, y and `saved` stay |

Both assertions are rewritten in the candidate; the suite then has 17 rows and 0 failures.

## 4. Sonnet's controls (accepted in 9.18)

`dev/physical_write/sonnet/controls2/EXPECTED.tsv` (`c8e80aeb1`, 25 rows): three change, 41 to 42 (`name_group`,
`method_group`, `path_group`); the index rows stay; `D\const\x := 7` and `D\immutable\x := 7` are three-line records
until the path-step slice; `plain_long_path_write` is the debt of one store by the declared type.

## 5. The candidate's criterion

- Exactly two graph verdicts differ from the base: `received_assignment_snapshots` (4 at `Literal()`) and
  `received_structure_values` (2 at `Own()`), both FAIL. A third differing row stops the acceptance.
- Self-tests 17/0 with the two assertions of section 3.
- Sonnet's 25 controls at `EXPECTED.tsv`; Fable's visibility control (D with `first` and `second`) is run and its
  outcome reported.
