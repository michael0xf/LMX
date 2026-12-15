# PNX: the 15 set rows that read a computed declaration through a path (written before any code)

Sonnet, 2 December 2026, for Opus to confirm. PNX is the book's `#path-reads-no-execution` (LMX_semantics.en.md:2033; the author, 17 Nov): a path read gives the RECORD of the selected declaration and executes
nothing. The one place that executes is `lmx_graph_step` (`lmx_graph_run.lm2`): after `lmx_graph_binding_read` it calls `lmx_graph_declared_value` for every deferred declaration
(`lmx_graph_deferred_kind` 1, 5, 6, 10); that is the only caller of `declared_value`. Its comment quotes the stale 15 Nov wording (`call-frame-20261115`).

## How the rows were found and how the outcomes were measured

- Found: a counting breakpoint on `lmx_graph_declared_value` over all 665 rows of the graph set (`graph_trans-prod.exe 0 entry 0 -- run SRC 1`, the command of the set's `interp.log`), a4b tool. 15 rows hit it,
  649 do not; every hit has `lmx_graph_step` as caller. Data: `scan.tsv` here (row, hits, answer); the scripts `scan_declared_value.py`, `count.gdb`, `decl_info.py`, `pnx_sim.py` are beside it (gdb, a4b `graph_trans-prod.exe`).
- The written value of each hit was classified (gdb, `decl_info.py`): a REFERENCE ATOM (a bare name, `@name`, `@(...)`, a `\` path) or a call/expression.
- Measured: PNX is simulated on a4b by returning from `lmx_graph_declared_value` at its entry (the record stays what `binding_read` gave) for every declaration whose value is NOT a reference atom
  (`pnx_sim.py`); reference atoms are resolved as now. The answers below are the interpreter's answers of that run. Nothing is changed in the sources.
- All 15 rows are `interp=FAIL` in the a3c and a4a/a4b sets already (the printed graph after the run keeps its root statements unexecuted, the golden has their values): none of them can regress from a pass.
  Their verdict comparison is by `verdict_cmp` (equality with the base run), so each change of the answer below IS a change of the verdict.

## The rule applied to a declaration that a path reaches

| the declaration's written value | what the path gives | what executes |
| --- | --- | --- |
| a literal, a reference atom: `@: x last`, `@: p Model`, `@: h f1`, `@: payload leaf\data`, `@: n int @(leaf\data\count)` | the reference's referent (resolved lexically from the declaration: a bare name backwards and upwards from the holder, a `\` path absolute) | nothing: a reference atom selects |
| a call or an expression: `@: R merge(M; N; ...)`, `@: pick factory()`, `int: p touch()`, `int: dependent seeded + 1` | the RECORD of the declaration (a Structure of its pieces) | nothing |

A step into the record by a field name that the record does not have is the answer 3 (no such field). A record received by an int place is the refusal of the table (11); received as an actual of a function it is
the admission refusal (4).

## Rows whose value is a call or an expression (8): the path now gives the record

| row | declaration read by path | path read | a4b now | PNX (simulated) | by the rule |
| --- | --- | --- | --- | --- | --- |
| `merge_reference` | `@: R merge(M; N; (@: p int @N\a))`, `@: S merge(M; (@: p int @N\a); N)` in `main` | `main\data\R\a := 9`, `\main\data\R\p`, `main\data\R\a`, `@: observed_R main\data\R`, same for S (7 hits) | ok (graph printed unexecuted, golden FAIL) | **answer 3** | The first step into R names field `a`; the record `@: R merge(...)` has no field `a`: 3. The golden's executed lines (`int: r_seen 9`, `observed_R: int a 9 @: p int @a`) belong to the old rule and go; the row answers 3 at its first path write. |
| `merge_held` | `@: pack merge(mytest\args; (int: a 5))` | `int: r mytest(main\data\pack)` | answer 3 | **answer 4** | The path gives the record of `pack`; as the actual of `mytest` it is no `args` Structure of the function: the admission refuses (4). The golden (`int: r 35`, `observed_pack: int c 3 / int a`) goes. |
| `own_initializer` | `int: dependent seeded + 1` (and `tick`'s data) | `int: dependent cached\data\dependent` | answer 5 | **answer 11** | `cached\data\dependent` gives the record of `int: dependent seeded + 1`; an `int` place receiving a Structure: no pair, 11. The golden (`int: dependent 2`, `int: calls 1`) goes. |
| `received_field_read_refused` | `@: Holder (int: p touch())` | `int: observed length(Holder\p)` | answer 4 | **ok** | `Holder\p` is the record, a Structure: `length` of it is a number; `touch()` never runs, so `calls` stays 0. The row's purpose (a number is no Structure: length refuses it) was the 15 Nov rule; by PNX the row answers ok and its golden changes `int: calls 1` to `int: calls 0`. Needs a ruling: keep as a PNX witness (expected ok, calls 0) or retire. |
| `known_data_deferred` | `@: Box (@: pick factory())` | `int: result Box\pick` | ok | **answer 11** | `Box\pick` is the record; the `int` place refuses it (11) at that statement, `after := 2` and `main()` do not run, so `Observed` stays `before 0 / after 0` and `calls 0`. The golden (`int: result 7`, `before 1`, `after 2`, `calls 1`) goes. |
| `merge_nested_part` | `@: R merge(A; B)` | `int: u main\data\R\P\u`, `\v`, `int: x main\data\R\x`, `@: observed_R main\data\R` (4 hits) | ok | **answer 3** | The first step `R\P` into the record names a field the record does not have: 3. |
| `received_assignment_snapshots` | the group written value of `@: Number State\data\number` family | `@: Number State\data\number`, `State\data\k := 5` | ok | **ok** (same graph) | The one hit gives a record that the row only stores by reference (`@: Number`, `@: Literal`); the answers do not change in the simulation. To confirm at the build: the printed `Number` and `Literal`. |
| `descriptor_merge` | `@: R merge(f1; f2)` in `main` | `@: observed_R main\data\R` | ok | **ok** (same graph) | The row only takes the reference to R; `r1`, `r2` are computed in `main` (an activation, not a path). `observed_R` prints the record instead of the merged Structure. |

## Rows whose value is a reference atom (7): unchanged

These declarations stay read through a path: the path gives the referent, resolved lexically from the declaration (the holder's scope, not the activation's rows). The simulation keeps them and their answers are
the same as now; what can still move is only a name that the activation's rows and the holder's places answer differently, which no one of these rows has to my reading.

| row | declarations read by path (reference atoms) |
| --- | --- |
| `known_data_mutable_alias` | `@: Calls (@: first last; @: last a)`: the bare name `last` |
| `place_reference_launch` | `@: p Model`, `@: q Add` (bare names) |
| `copy_held_state` | `@: left leaf`, `@: right leaf` (names), `@: payload leaf\data` (a `\` path), `@: count_place int @(leaf\data\count)` (`@` over a path): 6 hits, all reference atoms |
| `declare_forms` | `@: p Model` |
| `k3_reference_places` | `@: h Box` (answer 3 now and after) |
| `reference_alias` | `@: h f1`, `@: P M` |
| `reference_work` | `@: p A`, `@: pending A` (answer 3 now and after); its `@: own merge(A; B)` and `@: body merge(A; B)` are not read by a path in the run (no hit) |

## control_flow

Its a3c verdict is `exit TIMEOUT` (the root loop `while: (root_loop < 2) ((:= root_loop (root_loop + 1)) (mark))` does not end in the interpreter); a longer bound (900 s, gdb count) does not end either, so there is no
count. Its source reads `mark\data\calls`, a plain int, through a path: no computed declaration is read by a path. It is not a PNX row.

## The 649 other rows

No hit of `lmx_graph_declared_value`: PNX does not touch them. The a4b set runs them as before.

## What the change is, once these rows are confirmed

`lmx_graph_step`: the call of `lmx_graph_declared_value` goes for a declaration whose value is a call or an expression (deferred kinds 1, and 5, 6 with a call or expression value, and 10): the step returns
the record. A reference atom is resolved as a reference atom (the holder's scope, lexically). `declared_value`'s remaining users: none. About 15 lines in `lmx_graph_step`, the deletion of `lmx_graph_declared_value` and
its export-free body (it is in `lmx_graph_run` only).
