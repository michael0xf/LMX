# battery-str07, item beta — the kernel literal→value path (before any implementation)

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13, task (β). Read-only; no implementation.

Files named by the task:
- dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2 — the run kernel (the interpreter). This
  workspace holds only two overlay files (lmx_graph_run.lm2, lmx_graph_copy_owned.lm2).
- dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2 — the kernel's graph/leaf write module, where
  lmx_graph_leaf_store_atom is defined.

Line numbers below are the current working copies (Windows and /opt/apps/LMX agree; the files were
diff-checked by line anchor).

## The three functions

### lmx_graph_string_bytes — lmx_graph_run.lm2:17027

The ordinary reading of a written string literal. Gate: the word text begins and ends with `"`
(:17040-17042). Decodes the C99 escapes: `\" ' ? \`, `\a \b \f \n \r \t \v`, octal (up to three
digits, ≤255), `\x` (any number of hex digits), `\u` (4) and `\U` (8) → the character's UTF-8;
a backslash before a physical line break (and `\`\r\n) joins the lines and contributes nothing
(:17071-17078). An unescaped `"` or a line break inside the literal is malformed → refusal (:17052).
The result is a calloc'd byte buffer + count; a zero byte decoded from an escape is data here.

### lmx_graph_string_literal — lmx_graph_run.lm2:17196

The predicate: text ≥ 2 bytes, first and last byte are `"` (the P0 gives a word whole). Note: a
raw-series word such as `"""x"""` passes this naive test — the raw series is decided later, and
today negatively, by string_bytes refusing the unescaped inner quotes.

### lmx_graph_literal_chars — lmx_graph_run.lm2:17212

THE literal→value step. Allocates an owned Array<Char> of the execution
(`lmx_array_new_chars_with_reference` with `LMX_TYPE_ARRAY_OF_CHAR`, the byte count in the
reference, :17222), memcpy of the ordinary reading (:17229), 0 + the array in out; 4 without
memory; 5 for a literal the reading refuses. Per its own comment (:17207-17211): «An ordinary
temporary of the execution: an owned array of the arena, as the int cell of a written number is
(lmx_graph_int); nothing is interned and no table keeps it.»

### lmx_graph_string_value — lmx_graph_run.lm2:17179

The contract-of-a-name reading: string_bytes, then intern of the bytes; 0 for a literal holding a
zero byte (:17176-17178, :17184-17185).

## Does the path «atom-literal → []char value» exist? — YES

lmx_graph_eval_value (lmx_graph_run.lm2:11604), at :11679-11682:

```
    if: kind = 2 && lmx_graph_string_literal(g, raw) != 0
        # A written string literal demanded as a VALUE is an Array<Char> of the bytes of its ordinary reading
        # (the prerequisite П1 of the names); the graph keeps the word, nothing was computed when it was built.
        return: lmx_graph_literal_chars(g, raw, out)
```

What it decodes today: the ORDINARY literal only — plain bytes plus the C99 escapes and the
backslash line joins listed above. It does NOT decode the raw series (N 3..80): there is no
N-reader branch anywhere in the value path, and for a raw-series word the ordinary reader
refuses (unescaped `"` inside → literal_chars answers 5; string_value answers 0; name_value 0;
priority_key 3). So the raw form has no value reading today — refusal, not wrong bytes.

## Who calls it (which kernel operations demand a literal as a value)

Callers of lmx_graph_eval_value (lmx_graph_run.lm2, file:line → enclosing fn):
- :668, :730 → lmx_graph_operator_value (:644) — operator operands.
- :4265 → lmx_graph_eval_deref_write (:4260) — `@p := v`.
- :4534 → lmx_graph_eval_update (:4480) — compound assignment/update RHS.
- :6597 → lmx_graph_read_received_value (:6591) — a value demanded by a receive contract.
- :9855, :9882, :9909 → lmx_graph_block_body (:9795) — statement expressions.
- :10895 → lmx_graph_eval_record (:10827) — record/Structure field values.
- :11484 → lmx_graph_piece_counts_run (:11439) — piece counts.

Non-eval consumers of the literal readings:
- lmx_graph_priority_key (:13281), at :13298-13299 — a literal key of an already-ready property
  (dispatch key): string_value → interned bytes; a zero byte refuses (3) at :13315-13317.
- lmx_graph_name_value (:17255), at :17263 — the receiver name contract (`fn: name := "test"`
  creates test): string_value for a quoted word, the word text otherwise.

Formal admission note: lmx_graph_read_formal_value_in (:9003) routes actuals through the C-side
`c.lmx_graph_leaf_walk_value` / `c.lmx_walk_value_cell` + lmx_graph_admit_value_in (:8889) — not
through the L2 literal_chars path. That C walker is a separate kernel route; whether IT converts a
word actual for a []char formal is not answered by the three L2 fns named here.

## lmx_graph_leaf_store_atom — not a string path

Defined in sonnet/s5/src/l2src/lmx_graph.lm2: `lmx_graph_leaf_store_atom_in` :2784,
`lmx_graph_leaf_store_atom` :2836 (thin wrapper over the graph's arena). It takes a cell of kind 0
or 1 (a scalar; anything else → 4, :2791-2793), renders the value to text by the cell's ABI text
function (`abi\text`, :2821), prepends `-` for the walker's signed literal (`negative`, :2817), and
re-reads that spelling with lmx_graph_literal_read → lmx_graph_leaf_record_literal (:2824-2826).
It is the scalar cell → literal-spelling → leaf record write, NOT a literal → []char value
conversion; it never touches string words.

Call sites (helper/s5/src/l2src/lmx_graph_run.lm2, file:line → enclosing fn):
- :3722 → lmx_graph_frame_path_leaf (:3704).
- :4217 → lmx_graph_write_index_received (:4187).
- :4276 → lmx_graph_eval_deref_write (:4260).
- :4806, :4811, :4912, :4916 → lmx_graph_eval_assignment_value (:4686).
- :8735 → lmx_graph_admit_field (:8696).
- :8889 → lmx_graph_admit_value_in (:8784).
- :11163 → lmx_graph_literal_places (:11141).
- :12478 → lmx_graph_static_actual (:12451).
- :14727, :14736 → lmx_graph_frame_leaf_store_atom (:14704).

## STOP-CHECK verdict

The stop-condition does NOT fire: the path exists and is wired into execution. The interpreter
today makes a real value from a written string literal — an owned Array<Char> of the ordinary
reading, escapes decoded, line joins applied, at lmx_graph_eval_value:11679-11682 →
lmx_graph_literal_chars (lmx_graph_run.lm2:17212) — and the name/key contracts consume the same
ordinary reading through lmx_graph_string_value. What the path lacks is ONLY the raw series
(N 3..80): no branch reads it, and a raw-series word is refused today (5 / 3 / 0 by the three
consumers). Any strings-2 work on the literal→value path is an ADDITION of the raw-series
decoding beside the ordinary reading, not a creation of the path.
