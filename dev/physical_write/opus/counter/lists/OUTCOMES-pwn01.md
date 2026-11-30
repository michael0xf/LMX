# The physical-write counter pwn01: the outcome of every row by the rule

Opus, 30 November 2026. The design is `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md`, draft 6, with Fable's
decisions in section 9 of his review. The counter tree is `dev/physical_write/opus/counter/tree` (`make_pw_counter.py`).
The run is `build2/opus-s2/pwn01`: four parts of the graph set and the kernel self-tests. The raw lists are
`counter-lists-pwn01.tsv` (71 sources) and `graph-rows-by-tag.tsv` (55 graph rows). Haiku gathered the facts of the 55
rows in `dev/physical_write/haiku/COUNTER-ROWS.md` (`e69800cab`). Opus computed the outcomes below. Facts read from a
file are marked by the file; conclusions from reading code carry "(reading)".

Lines that printed nothing: R8, R13, R16, R41, all lines of the emitter (EMIT-2, CTX-OWNKIND, EMIT-METHOD-0,
EMIT-ROOT-0), the native L2 index lines, SLOT node and SLOT cell.

## 1. How the right side changes

Today the int branch reads the right side with `lmx_graph_eval_number`. The design reads it with
`lmx_graph_read_received_value` at contract 0, which is `lmx_graph_eval_value`.
- A call is evaluated the same way on both routes:
  - `fncall`: `lmx_graph_eval_fncall_value`;
  - `call`: `lmx_graph_eval_explicit_call_value(…, 1, …)`;
  - any other application: `lmx_graph_eval_application_value(…, 1, …)` (`lmx_graph_run.lm2:8062-8079`, `:8695-8714`,
    `:6695-6721`).
- Only the reception of a successful result differs. `lmx_graph_result_int` answers 5 when no result is present and 4
  when the result is not an int (`:4891-4906`). `lmx_graph_result_cell` gives the cell (`:6163-6193`).
- A return is received by the described result inside the call: `lmx_graph_return_value` → `lmx_graph_result_receive`
  → `lmx_graph_result_receive_as` (`:5107-5122`, `:4906-4942`). A successful call whose described result is int
  therefore carries an int NUMBER, and `lmx_graph_result_cell` gives an int cell: rule b.
- A described result that is missing at the end of the body is the call's own 5 (`lmx_graph_launch_prepared`,
  `:8461-8462`). A consumed call with no described result is also its own 5 (`:7777`, `:8453`).
- `lmx_graph_result_int` never answers 2 or 3.
- A bare name: `lmx_graph_operand_read` and `lmx_graph_named_int` share `lmx_graph_input_take` and
  `lmx_graph_resolve_binding_context`. For an int cell, `lmx_graph_operand_read` calls `lmx_graph_named_int` itself
  (`:1661-1704`).

## 2. Graph rows

### 2.1. Unchanged: 49 rows

**INT-EVAL, 48 rows.** Tag counts: 2 (1 row), 3 (13 rows), 4 (13 rows), 5 (21 rows). Every right side is a call, except
the bare names of `codebody_own`. Every callee describes an int result (`fn: … int`), or it is a structural call over
data that describe `return: int` or no result.
- Each row's header names a refusal inside the call: a read without a value, an admission, a const write, no
  candidate, R82, a return of an unsuitable type (`sc_result_type_mismatch`: `lmx_graph_result_receive_as`), or a
  missing result (`sc_result_end_without_return`, `sc_result_bare_return`: `lmx_graph_launch_prepared`).
- The answer is the call's own on both routes, and the field keeps its value. The verdicts stay byte for byte: 43 PASS
  and 5 FAIL (`codebody_own`, `declsel_both_readings`, `select_computed_opened`, `select_receiver_sole_ref`, each with
  today's answer).
- `codebody_own`: `int: result (delayed)` is a deferred declaration (`lmx_graph_deferred_kind` = 1, `:226-247`).
  `lmx_graph_resolve_binding_context` with prepare 1 answers 5 for it (`:3135-3138`). Both readers call it first, so
  the answer is 5 on both routes (reading).

**DESCENT, `private_path_write`.** Piece 1 takes the same slot inside `private: (int: x 10)`, through
`lmx_graph_step_place` instead of `lmx_graph_receiving_place`. Rule b puts `{int 33}` named x there, as today's int
path write does. The dump `private: ((int x 33))` and 2133/2133/33/2033 stay, so the row stays PASS.

### 2.2. Changed: 6 rows

| row | today | by the rule |
| --- | --- | --- |
| `checks_reference_path_int_takes_structure` | PASS, 4 (R11) | 0, q kind 6, see a |
| `checks_reference_path_structure_takes_int` | PASS, 4 (R11) | 0, p kind 5, see b |
| `uninit_reference_visibility` | PASS, 0 | 0, `after_null` 2, see c |
| `path_write_double_field` | FAIL, 4 (KIND) | 0, its expectation holds, see d |
| `received_assignment_snapshots` | FAIL, 0 | 4 at `held_n`, see e |
| `received_structure_values` | FAIL, 5 | 3 at `Own()`, see f |

a. `shared\Observed\q := A[0]`, where `q` is `@: q int` and `A(B(int: w 2))`.
   - `A[0]` is `lmx_graph_index_parts`: an untyped reference (`lmx_graph_ref`, kind 7, `LMX_TYPE_GRAPH_REF`) to what
     slot 0 holds, the Structure B (`lmx_graph.lm2`, `lmx_graph_index_parts`, `lmx_graph_ref`).
   - Rule e: the address is not an int cell, so q becomes a pointer record of kind 6 that holds B's address, named q.
     Then `seen := 1` runs, and the answer is 0 in all three executors.
   - The expectation of answer 4 changes to: q is a kind-6 record holding B, seen is 1.

b. `shared\Observed\p := A[0]`, where `p` is `@: p 0` and `A(int: v 1)`.
   - `A[0]` is an untyped reference (kind 7) to v's int cell. Rule e: p becomes a kind-5 record holding v's address.
   - `seen := 1` runs, and the answer is 0.

c. `D\p := @(data\i)`: `@` gives `lmx_graph_ref_int`, of kind 5. Rule d writes a kind-5 record, so `after_set` stays
   1001025 and `seen` stays 7.
   - `D\p := 0` writes the number 0. Rule b: `{int 0}` named p replaces the reference record ("any value, 0 included",
     the book line 392).
   - `typeof(D[0])` is then the type of an int cell, which is 2 (`typeof.expected`: `t_cell 2`). So `after_null`
     changes from 1001025 to 2.
   - In the dump, D's field is the int p 0. `before_write` stays 1001028.

d. `shared\Values\d := 2.5`. The literal is a value cell of the double row of the primitive catalog (the grammar
   #numbers, the header of `literal_typed_spellings`).
   - `lmx_graph_eval_value` reads it through `lmx_graph_scalar_operand` (kind 0, a scalar pool). Rule c gives a new
     double cell named d (reading).
   - The dump is `Values: (double d 2.5)`, as expected, so all three executors pass. Native loses the emitted L3 kind
     check (piece 6).

e. `node\held := (k)` in `literal()`, where held is `@: held ()`.
   - At contract 0 the group `(k)` is a grouped name: `lmx_graph_group_expression` gives 1 for one word without a name.
   - `lmx_graph_eval_value` returns the value of `k` (`:6778`). Rule b: held becomes `{int n}`, with n the value of k
     as read there.
   - `int: structural Literal()` is unchanged. Then `int: held_n length(State\data\held)` answers 4:
     `lmx_graph_length` of an int cell (`lmx_graph.lm2`).
   - The run answers 4, and native and forced stop. `outside` and `changes` are not reached.

f. `data\held := (missing_path)` in `Own()`. At contract 0 the grouped name is read. `lmx_graph_operand_read` finds no
   declaration and answers 3 (`:1693`).
   - `Own()` answers 3 and the run stops there. Today's later 5 is not reached.
   - Forced reached the same kernel write (its CONTRACT2 line). Native printed no CONTRACT2 line: the emitter prepared
     the operand. Under the design the emitter reads it at contract 0, so native stops, at `Own()` (reading).

Rows e and f follow from the decision "contract 0 for the path forms" (Fable 9.6, condition 3). In both, a written group
goes into a field of kind 6. Today the field's kind chooses contract 2, and the group stays literal.

## 3. Kernel self-tests

| self-test | lines | decision |
| --- | --- | --- |
| `graph_fn_data_typed` | SLOT barrier :368; INDEX-NUMBER :386, :399 ×2; SLOT access :389 | as decided (design §9) |
| `graph_mutation` | REF-NUMBER native, the typed null in :396-447 | as decided (design §9) |
| `graph_private_binding` | DESCENT | unchanged: the same slot |
| `graph_scalar_working` | CONVERT, `Protected` :437 | changes; not in §9, see below |

The line numbers of `graph_fn_data_typed` are those of Sonnet's dry copy. The two bound assertions shift them by 6
against the design's :380, :383 and :393.

`graph_scalar_working.lm2:437` (the `Protected` code, `data\x := data\y`, over `immutable_data`):
- Today x is `immutable_x`, a cell of pool `-FOREIGN` that blocks a write (`lmx_range_write_exact_blocked`).
  `lmx_graph_store_path_scalar` makes a fresh cell of the old cell's pool (CONVERT). The store into it is blocked, and
  the answer is 4.
- By rule c the new cell is of y's pool (`+FOREIGN`, `abi`, `physical`), holds y's bytes (`precise`) and takes y's
  context (`alias_source`, `model_a`). `lmx_graph_write_element` replaces slot 0 without the barrier, so the launch
  answers 0.
- What stays: `immutable_x` keeps its zero bytes and its context `before`; y and `saved` stay.
- What changes: `lmx_graph_get(immutable_data, 0U)` is the new cell, not `immutable_x`.
- The assertion becomes the observations of this case. The case `rejected` (`:443`, `copy_code`, bare names) is no
  physical write and stays.

## 4. What the counter does not see

pwn01 printed a line only where today's route refuses or converts. Two classes of rows change without a line:

A. **The kind of a reference record.** Today `lmx_graph_store_path_reference` and `lmx_graph_path_reference_store` make
   the record of the field's kind (`lmx_graph_own_kind`, or `lm_graph_path_context` in native). By rules d and e it is
   the value's kind.
   - A kind-6 value admitted into a kind-5 field, or a kind-5 value into a kind-6 field, changes the record. The dump
     changes (`@: p int @y` against `@: p @y`), and so does `typeof`.
   - A value of kind 3, 8 or 9 that today's admission accepts answers 4 by rule a.

B. **An int read through another value.** The int branch succeeds where `lmx_graph_eval_number` reads an int through a
   value that is not an int cell:
   - the `FOREIGN` result of a call (`lmx_graph_result_int`, `:4894-4897`);
   - a name whose value is not an int cell (`lmx_graph_named_int` → `lmx_graph_value_int`);
   - a path read whose value is not an int NUMBER (`lmx_graph_eval_chain`).
   By the design, `lmx_graph_eval_value` gives that value itself, and rule c, d or f writes it.

Proposal: counter pwn02 on the same base, with these lines.
- Class A, on both reference routes:
  - `PW-REF-KIND f v`: the field's kind f differs from the kind rule d or e gives the value;
  - `PW-REF-PLACE k`: the value is of kind 3, 8 or 9.
- Class B, between markers around the int branch:
  - `PW-INT-VIA-FOREIGN`;
  - `PW-INT-VIA-NAMED k`;
  - `PW-INT-VIA-CHAIN`;
  - an emitter line for an int path write whose operand the emitter does not type as int.

The lines would be extracted as for pwn01, each row would get its outcome by the rule, and all of it would go to Fable
before the candidate's run.
