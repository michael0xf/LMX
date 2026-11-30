# Controls of the physical write: programs and base before code

Sonnet, 30 November 2026. Request ID `OPUS-SONNET-PHYSICAL-WRITE-CONTROLS-20261130-22`. Task:
`dev/physical_write/opus/TASK-SONNET-CONTROLS.md`. Design: `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md`, draft 4,
section 5. Interpreter only: no native build, no machine lock, no kernel or tool edits.

## Commands and tools

```
python -I -B dev/physical_write/sonnet/run_controls.py build2/sonnet-physw/base-02
SOURCES=dev/physical_write/sonnet/twins python -I -B dev/physical_write/sonnet/run_controls.py build2/sonnet-physw/twins-02
```

Each run is
`build2/lmx_dev/native/lmx-dev.exe --root C:/Nyasha_Planet/LMX sandbox-build --cwd <out>/<label> -- <graph tool> 0 entry 0 -- run <file>`.

| label | graph tool (`graph_trans-prod.exe`) | sha256 |
| --- | --- | --- |
| s1k04 (accepted kernel) | `build2/opus-s1/stage-s1k04/opus-s1k04-graph02/` | `c4e6487d049a2fb090d0adaf9f8289124457078eee5a780f5b0004fca05367e3` |
| s2k04 (S2 fix candidate) | `build2/opus-s2/stage-s2k04/opus-s2k04-graph02/` | `b0fea39b7e4542add206ea6d1193248aa277b50ec52b92af243183b9f69439c0` |

## Base

"run N" is `graph: run answered N`; "exit N" is the exit code of the program. "Same graph" compares the printed
GRAPH-BEFORE and GRAPH-AFTER of the run. No control is refused by the parser or the builder.

| control | expected after the change | s1k04 | s2k04 | note |
| --- | --- | --- | --- | --- |
| through_record | exit 47 | run 4 | run 4 | same graph; the read `D[0][0]` of an int under `const:` works (twin record_read, exit 41) |
| through_record_zero | exit 40 | run 4 | run 4 | same graph |
| record_element | exit 47 | run 4 | run 4 | same graph |
| emitted_store | exit 47 | run 4 | run 4 | same graph; over an int field the same program gives 47 (twin emitted_int_write), the chain read gives 41 (emitted_chain_read) |
| emitted_store_zero | exit 40 | run 4 | run 4 | same graph |
| name_over_fn | exit 47 | run 4 | run 4 | same graph; over an int field `read` the same program gives 47 (name_int_write) |
| occurrence_last | exit 57 | exit 57 | exit 57 | **already so**: both declarations are int; GRAPH-AFTER differs in one line, `int: x 2` becomes `int: x 7`; without the write 52 (occurrence_read_only) |
| index_form | exit 47 | run 4 | run 4 | same graph |
| index_form_zero | exit 40 | run 4 | run 4 | same graph |
| bound_past | refusal 7 | run 7 | run 7 | **already so**; without the write exit 40 (past_removed) |
| bound_array_twin | refusal 7 | run 5 | run 5 | **cannot reach its expectation as written**, see below |
| bare_name_frame | refusal, graph unchanged | run 3 | run 3 | **already so**, same graph; the answer is 3 for an undeclared name too (bare_name_unknown), so the exit does not tell the place contract from an unresolved name; with a declaration in place of the assignment exit 40 (bare_name_replaced) |
| immutable_record | exit 47 | run 4 | run 4 | same graph |
| scalar_copy | exit 41, and `x` of S is a size_t 3 in GRAPH-AFTER | run 4 | run 4 | same graph; changed from the task, see below; without the path write exit 41 (scalar_nowrite) |

## Where the programs differ from the task

### bound_array_twin: an `Array<@>` of size 1 cannot be made in a program

- `[1]@: arr` without an initializer has no storage: `length(D\arr)` answers 5 (twin array_length), and so does the
  write past it, in D and at the root (array_root). The declaration alone runs (array_declared_only, exit 40).
- An initializer is refused by the builder: `[1]@: arr [T]` gives `graph: build answered 2`
  (array_pointer_initializer).
- The file `controls/bound_array_twin.lm2` keeps the form of the design. An int Array of size 1 written past its
  length answers 7 already (array_int_past); a number written inside it answers 4 today (array_int_inside).
- Opus decides which twin to take: the int Array, or an `Array<@>` made by a self-test through the C entry
  (`tests/dyn/graph_fn_data_typed.lm2:330` makes one with `lmx_array_new_owned`).

### scalar_copy: size_t, and the value is read from the printed graph

- The exit `40 + S\x` cannot carry a scalar of another type on the base interpreter: int arithmetic over a size_t
  answers 4 (scalar_size_add), and so does a comparison of two size_t locals (scalar_size_compare).
- `u8` cannot be the local: declared in the body of a method it answers 3 (scalar_u8_body); declared in the data it is
  admitted (scalar_u8_data), and a bare assignment to it from another u8 answers 4 (scalar_u8_assign).
- The program therefore declares `size_t: d 3` and `size_t: later 9` in the data of the method, writes `S\x := d`, then
  `d := later` (admitted: scalar_size_assign, exit 41) and returns 41. After the change GRAPH-AFTER must show `x` of S
  as a size_t holding 3, not 9.

### The root of the emitted controls

- record_element, emitted_store, emitted_store_zero, name_over_fn, occurrence_last and scalar_copy hold their
  Structure in the root data group `(` … `)`, so that `@: shared node[0]` names the group. With the Structure itself as
  the first element of the root, a name step through that alias answers 4 (root_alias_named_structure). The reads are
  therefore `shared[0][0]`, the element `D[0]` of the task.
- index_form reads `D[0][0]`, the element that `D\const[0]` selects.

## Native executor

Each control names it in its comment, by the rule of the task: the walker for a path through a modifier record, the
emitted store otherwise. Not checked here, there is no native build. For bound_array_twin the comment says that it is
not established: the path has no modifier record and its root is not named through `@: shared node[0]`.

## Files

- `controls/` — the 14 programs.
- `twins/` — 22 programs without the write under test or with a form the base accepts; each starts with its purpose.
- `run_controls.py` — the runner.
