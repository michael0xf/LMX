# Controls of the physical write: programs and base before code

Sonnet, 30 November 2026. Request ID `OPUS-SONNET-PHYSICAL-WRITE-CONTROLS-20261130-22`, with the revision after Fable's
answer. Task: `dev/physical_write/opus/TASK-SONNET-CONTROLS.md`. Design:
`dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md`, draft 4, section 5. Interpreter only: no native build, no machine
lock, no edits of the kernel, the tool or `selfbuild/`.

## Commands and tools

```
python -I -B dev/physical_write/sonnet/run_controls.py build2/sonnet-physw/base-04 > build2/sonnet-physw/base-04.txt
SOURCES=dev/physical_write/sonnet/twins python -I -B dev/physical_write/sonnet/run_controls.py build2/sonnet-physw/twins-04 > build2/sonnet-physw/twins-04.txt
```

`base-04.txt` holds the 16 controls and `twins-04.txt` all 27 twins, each on both kernels.

Each run is
`build2/lmx_dev/native/lmx-dev.exe --root C:/Nyasha_Planet/LMX sandbox-build --cwd <out>/<label> -- <graph tool> 0 entry 0 -- run <file>`.

| label | graph tool (`graph_trans-prod.exe`) | sha256 |
| --- | --- | --- |
| s1k04 (accepted kernel) | `build2/opus-s1/stage-s1k04/opus-s1k04-graph02/` | `c4e6487d049a2fb090d0adaf9f8289124457078eee5a780f5b0004fca05367e3` |
| s2k04 (S2 fix candidate) | `build2/opus-s2/stage-s2k04/opus-s2k04-graph02/` | `b0fea39b7e4542add206ea6d1193248aa277b50ec52b92af243183b9f69439c0` |

A comment line `# GRAPH-AFTER <holder> element <n>: <text>` of a program is compared by `run_controls.py` with that
element of the graph printed after the run; the output line ends with `after ok` or `after differs`.

## Base

"run N" is `graph: run answered N`; "exit N" is the exit code of the program. "Same graph" compares the printed
GRAPH-BEFORE and GRAPH-AFTER of the run. No control is refused by the parser or the builder.

| control | expected after the change | s1k04 | s2k04 | note |
| --- | --- | --- | --- | --- |
| through_record | exit 47 | run 4 | run 4 | same graph; the read `D[0][0]` of an int under `const:` works (twin record_read, exit 41) |
| through_record_zero | exit 40 | run 4 | run 4 | same graph |
| record_element | exit 47, and `D` element 0 prints `int: const 7` | run 4, after differs | run 4, after differs | same graph; element 0 prints `const:` |
| emitted_store | exit 47 | run 4 | run 4 | same graph; over an int field the same program gives 47 (emitted_int_write), the chain read gives 41 (emitted_chain_read) |
| emitted_store_zero | exit 40 | run 4 | run 4 | same graph |
| name_over_fn | exit 47 | run 4 | run 4 | same graph; over an int field `read` the same program gives 47 (name_int_write) |
| occurrence_last | exit 57 | exit 57 | exit 57 | **already so**: GRAPH-AFTER differs in one line, `int: x 2` becomes `int: x 7`; without the write 52 (occurrence_read_only) |
| index_form | exit 47 | run 4 | run 4 | same graph |
| index_form_zero | exit 40 | run 4 | run 4 | same graph |
| bound_past | refusal 7 | run 7 | run 7 | **already so**; without the write exit 40 (past_removed) |
| bound_array_twin | refusal 7 | run 7 | run 7 | **already so**; an int Array, see below |
| bare_name_frame | refusal, graph unchanged | run 3 | run 3 | **already so**, same graph; the name is known in that frame: Call returns `Inner()`, exit 47 (bare_name_calls_inner); an undeclared name answers 3 too (bare_name_unknown); with a declaration in place of the assignment exit 40 (bare_name_replaced) |
| immutable_record | exit 47 | run 4 | run 4 | same graph |
| scalar_copy | exit 43 (49: the field follows `d`) | run 4 | run 4 | same graph; the base admits a size_t index: indexed by the local itself the read gives 43 (scalar_index_by_local); without the write 41 (scalar_nowrite) |
| pointer_field_zero | exit 40, and `S` element 0 prints `int: p 0` | run 4, after differs | run 4, after differs | element 0 prints `@: p int 0`; the write goes through today (pointer_zero_write_only, exit 41) and the field prints as before; the 4 is the read of the null reference, which the program without the write answers too (pointer_field_read_only) |
| pointer_field_int | exit 47, and `S` element 0 prints `int: p 7` | run 4, after differs | run 4, after differs | same graph, element 0 prints `@: p int 0`; the write is refused today (pointer_int_write_only, run 4); over an int field the read gives 45 (pointer_field_read_int) |

### Rows that must not change

| program | s1k04 | s2k04 | meaning |
| --- | --- | --- | --- |
| twins/array_int_inside | run 4 | run 4 | a number written inside an int Array answers 4 before and after |

## bound_array_twin and `Array<@>`

- bound_array_twin takes an int Array of size 1. The bound is the same line for both holders:
  `lmx_graph_index_write_parts` compares with the count of the node (`lmx_graph.lm2:3830`).
- The real `Array<@>` is in the dry copy `selftest-dry/`: `graph_fn_data_typed.lm2` with two assertions after the
  check 168, and the diff against `selfbuild/tests/dyn/graph_fn_data_typed.lm2`. An index write at 1 answers 7 for the
  `Array<@>` of size 1 (return 180) and for the Structure holder of one element (return 181). `git apply --check` of
  the diff passes. Sonnet did **not build or run** it; Opus takes it into the counter build.

**Debt.** `[1]@: arr` has no storage: `length(D\arr)` answers 5 (twin array_length), and so does the write past it, in D
and at the root (array_root); the declaration alone runs (array_declared_only, exit 40). Its initializer is refused:
`[1]@: arr [T]` gives `graph: build answered 2` (array_pointer_initializer).

## Notes on the programs

- scalar_copy declares `size_t: d 3` and `size_t: later 9` in the data of the method: `u8` in the body of a method
  answers 3 (scalar_u8_body) and a bare assignment to a u8 local answers 4 (scalar_u8_assign). The value reaches the
  exit through an index into `T` (ten int fields, 40 to 49), because int arithmetic and comparison over size_t answer 4
  (scalar_size_add, scalar_size_compare).
- record_element, emitted_store, emitted_store_zero, name_over_fn, occurrence_last, scalar_copy and the two pointer
  controls hold their Structure in the root data group `(` … `)`, so that `@: shared node[0]` names the group. With the
  Structure itself as the first element of the root, a name step through that alias answers 4
  (root_alias_named_structure). The reads are therefore `shared[0][0]`, the element `D[0]` of the task.
- index_form reads `D[0][0]`, the element that `D\const[0]` selects.

## Native executor

Each control names it in its comment, by the rule of the task: the walker for a path through a modifier record, the
emitted store otherwise. Not checked here, there is no native build. For bound_array_twin the comment says that it is
not established: the path has no modifier record and its root is not named through `@: shared node[0]`.

## Files

- `controls/` — the 16 programs.
- `twins/` — 27 programs without the write under test or with a form the base accepts; each starts with its purpose.
- `selftest-dry/` — the patched copy of the self test and its diff.
- `run_controls.py` — the runner.
