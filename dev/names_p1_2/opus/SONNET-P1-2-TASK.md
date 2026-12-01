# Task for Sonnet: П1.2, the code (Request ID OPUS-SONNET-P1-2-CODE-20261129-01)

From: opus, lead of plan v3. Design: `dev/names_p1_2/opus/DESIGN-P1-2-rev2.md`, agreed
by Fable (`OPUS-FABLE-P1-2-DESIGN-20261129-03`). Read §1–§3 of the design first; this task does not repeat the norm.
The task is the code only. I write the control rows, build, check and accept.

## 1. Expected behaviour

A formal declared with an array type receives an Array actual by one relation of the module of types:
1. Canonical identity of the two descriptions admits.
2. Otherwise the element requirement (base and depth) must be equal.
3. A requirement of one axis admits a value of any rank. If its axis has a written size, the size is compared with the
   value's current length.
4. A requirement of two or more axes needs the value's rank. Each axis the requirement fixes must equal the value's
   available extent. An axis fixed by the value's type is available as written. An open axis of the value is
   available only when it is its single open axis, the product of its other axes is positive, and the length divides
   exactly.

Admitted: the formal receives the value itself, with no copy and no retagging. Refused: answer 4, the common refusal.
A requirement of rank 0 (a typed pointer) keeps today's path and answer. A null referent is refused with 4 before any
header is read. The rows of the design §3 (1–10, A–R) are the expected results; I measure them.

## 2. Files: you write only these three

| File | What |
| --- | --- |
| `selfbuild/src/l2src/lmx_types.lm2` | the relation and its axis helper |
| `selfbuild/src/l2src/lmx_graph_run.lm2` | the transport condition, the branch, the frame side; the shared scan if it keeps every answer |
| `selfbuild/tools/build.lm2` | declarations of only the functions another module calls (`:1334` header text, `:3425` names list), as `lmx_types_record_reference` has |

**How you work:**
- Do not edit the shared checkout `C:/Nyasha_Planet/LMX`. Copy the three files from HEAD into
  `C:/Nyasha_Planet/LMX/build2/sonnet-p12/dry/selfbuild/` (same relative paths) and edit the copies. A4, which I am
  publishing, touches none of these three files.
- Deliver `build2/sonnet-p12/p12.patch`, made by `git diff --no-index` from each HEAD file to its copy, with paths
  relative to the repository.
- Do not build, do not take `machine.lock.d`, do not run lmx-dev checks, and do not launch subagents or reviewers.
- Do not touch `selfbuild/inputs.sha256`; I rehash it.

## 3. Edit points (line numbers at HEAD `5fa4b387e`)

1. **`lmx_types.lm2`, next to `lmx_types_reference_details` (`:754`):**
   - `fn: lmx_types_available_axes (const: (size_t@: axes); size_t: rank; size_t: length; size_t@: out) int`
     - fills `out[i]` with the extent of axis i, or `(cast: (size_t) -1)` when that axis is unavailable;
     - an open axis is written `(cast: (size_t) -1)`, as in `lmx_graph_flat_array_extent`;
     - a null `axes` with rank 1 is one open axis (the four fixed descriptions, `lmx_types.lm2:774-779`);
     - the product is checked against wraparound, as `lmx_graph_run.lm2:6206` does;
     - returns 1 when `out` is filled, 0 for invalid input.
   - `fn: lmx_types_array_admits (c.LmxArena@: arena; c.Lmx@: required; c.Lmx@: actual; size_t: length) int`
     - returns 1 admitted, 0 refused, and -1 when `required` is not an Array requirement (rank 0, or not a
       description), so that the branch reads the requirement once (Fable's economy note);
     - both descriptions are read by `lmx_types_reference_details`;
     - no `lmx_range_type_of`, no list of pool codes;
     - nothing is cached.
2. **`lmx_graph_run.lm2:4630`, in `lmx_graph_admit_value`:**
   - the condition becomes `out\kind = c.LMX_WALK_VALUE_REFERENCE && (c.lmx_graph_kind(g, (cast: (@) out\ref)) = 4 || out\type = c.LMX_TYPE_DESC)`;
   - then `cell := out\ref` without materialize;
   - the tag comes from `lmx_walk_value_cell` (`lmx_walk_values.lm2:1330-1331`);
   - `cell` may be 0, and the branch refuses it.
3. **`lmx_graph_admit_field` (`:4555`), before `if: lmx_graph_own_kind(g, formal) = 1`:**
   - when `lmx_graph_own_kind(g, formal) = 10`, read `required := c.lmx_types_record_reference(g\arena, c.lmx_graph_binding_leaf(g, formal))`;
   - a formal with its own initializer also has kind 10, and its requirement is the description of its own ready Array;
   - if `actual = 0`, refuse with 4 when the requirement is an Array requirement;
   - else read the actual's description (`lmx_types_record_reference(g\arena, actual)`) and its length (`(cast: (c.Lmx@) actual)\length`, the Lmx header);
   - call the relation: 1 gives `out[0] := actual` and returns 0; 0 returns 4; -1 falls through to today's code unchanged.
4. **The frame side, `lmx_graph_work_snapshot_value` (`:343`, the `else:` branch at `:364-375`):**
   - when the given value is a `LMX_WALK_VALUE_REFERENCE` tagged `LMX_TYPE_DESC` with a non-null `ref`, set `cell := value\ref` instead of `lmx_walk_value_materialize`;
   - this is the form of a reached local Array place (`lmx_graph_reach_array_place`, `:6435-6437`: `row\cell := storage`, `row\loaded |= 1`, `row\value` cleared);
   - follow that form, unless a reader of `row\value` for a supplied formal needs the copy. If you find such a reader, name it and keep `row\value`;
   - the readers `lmx_graph_length`, `lmx_graph_index_parts` and `lmx_graph_array_typeof` stay unchanged.
5. **`lmx_graph_flat_array_extent` (`:6192-6217`):**
   - it answers whether a count fits the axes; share one scan of the axes with the helper only if every answer stays the same;
   - "every answer" includes the order of events: the first zero extent returns `item_count = 0` at once, and an overflow before it returns 0;
   - if you cannot keep that exactly, leave it unchanged and say so, and I record the duplicate as a debt.

## 4. Sample of the house style (from `lmx_graph_run.lm2`)

```
fn: lmx_graph_flat_array_extent (const: (size_t@: axes); size_t: rank; size_t: item_count) int
    if: axes = 0
        return: 1
    ---
    int: missing 0
    ...
end: lmx_graph_flat_array_extent
```

- A comment above each function says what it answers, in plain sentences.
- `---` closes a block only where a level is left by more than one, as in the file.
- No blank line inside a block.

## 5. Your checks before delivery (static; I build)

1. The patch touches only the three files.
2. The new code holds no `lmx_range_type_of` and no `LMX_TYPE_ARRAY_OF_*` codes.
3. A table: each new branch of the relation, mapped to the design row that reaches it (1–10, A–R). Code that no row
   reaches is named.
4. The list of changed call sites and, for each, what an existing caller with a non-array formal now receives. This
   matters for the transport condition: a Structure-model formal with an Array actual now gets the Array, not a box.
5. Open questions, if any, with your recommendation.

Send the patch path and this note to opus by SendMessage, Request ID `OPUS-SONNET-P1-2-CODE-20261129-01`.
