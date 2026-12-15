# Dereference argument boundaries in the recovery hop

The current `l2_frontend_values.lm2` calls:

```lmx
lm_compiler_part_slot(mi, \out_part)
```

Here `mi` is an `int`, `out_part` is an `int@`, and the receiving signature
is `(int: mi; int: part) int`. The current call has two scalar arguments.
The frozen frontend rejects it with `has no argument part` because its
operand preparation can join the preceding bare name and the backslash
operand into one path across the comma.

The minimal recovery spelling is:

```lmx
lm_compiler_part_slot(mi, (\out_part))
```

The complete existing dereference becomes one grouped actual. There is no
cast, temporary source variable, changed expression, extra dereference or
producer adjustment. The grouping preserves the current argument boundary
for the older parser.

## Measured scope

The independent census in `dereference_actuals_inventory.json` covers all
28 raw P0, frontend and backend modules: 35,845 call shapes and 79,210 actuals.
It finds 53 whole raw `\name` actuals, all with explicit pointer declarations.
Of these, 41 follow quoted arguments and six are first arguments. Those
47 sites are retained. Two already-grouped sites are also retained.

Exactly six sites have the problematic bare-name predecessor:

| Module and canonical line | Call | Grouped actual |
| --- | --- | --- |
| `l2_frontend_values.lm2:1717` | `lm_compiler_part_slot` | `\out_part`, after `mi` |
| `l2_frontend_emit.lm2:7770` | `c.fprintf` | The second `\out`, after `usuf` |
| `l2_frontend_emit.lm2:19229` | `c.lm_compiler_source_field_slot` | `\made`, after `own` |
| `l2_frontend_emit.lm2:19231` | `lm_compiler_emit_root_head` | `\made`, after `into` |
| `l2_frontend_emit.lm2:19248` | `c.lm_compiler_source_field_slot` | `\made`, after `own` |
| `l2_frontend_emit.lm2:19250` | `lm_compiler_emit_root_head` | `\made`, after `into` |

All six bases are `int@` formals, all six dereferences produce `int`, and all
six predecessors are `int`. The known receiving formals are `int`; the
`fprintf` site supplies the corresponding `%d` variadic value. Its first
`\out`, immediately after the quoted format string, is unchanged.

`dereference_actuals.project(original_text, staged_path)` accepts only the
two pinned source files and the reviewed census. It verifies original UTF-8
positions, complete actual boundaries, the preceding name, the pointer
declaration and the receiving method source. Its only edits are:

```text
\name → (\name)
```

The result includes original-byte changes, source and inventory hashes,
receiving-source hashes and a reversible diff. It adds no predef or support
file. The adapter combines these ranges with the other independently
verified original-byte projections before spelling normalization.

`build/linux_seed_recovery/deref_actual_projection_01/receipt.json` records
the combined check: five grouping edits in emit, one in values, no overlap
with any other current projection, and rejection of a changed source. The
combined totals at this point are 37 edits in emit and two in values.

## Differential execution evidence

`probe_dereference_actuals.py` reproduces three distinct cases, each in bare
and grouped spelling, using the unchanged scalar-capable recovery producer:

| Case | Bare actual | Grouped actual |
| --- | --- | --- |
| Native two-argument method | Translation refuses: missing second argument. | Strict C compile and execution pass. |
| Fixed-signature C-door call | Translation refuses: path through a slot without a Structure. | Strict C compile and execution pass; callee runs once per call. |
| Variadic `c.fprintf` | Translation refuses with the same invalid-path diagnosis. | Strict C compile and execution pass; output is exactly `3,5,3,7`. |

The C-door control therefore demonstrates an observed rejection for these
`int` predecessors, not a proven silent miscompilation. It also confirms that
the remedy works without relying on a native-method arity check.

The own-method generated C captures the pointer once and dereferences it
once before the call. The printf case retains both source readings of the
pointer, with one native dereference for each reading and four separate
integer variadic values. The witness keeps the strict C99 flags and adds
`-Werror=format`; generated C is not edited.

Actual evidence:
`build/linux_seed_recovery/deref_actual_03/receipt.json`, status
`DEREFERENCE_ACTUAL_OWN_FOREIGN_VARIADIC_DIFFERENTIAL_PASS`.

Reproduce in a fresh private directory:

```bash
python3 dev/linux_bootstrap/seed_recovery/probe_dereference_actuals.py \
  --producer build/recovery-scalars/l2trans-recovery-scalars-O2 \
  --b0 build/recovery-frozen/l1trans \
  --source-dir build/linux_bootstrap_stage_01/src/l2src \
  --out build/recovery-dereference-probe
```

This is another bounded input projection for the same historical recovery
hop. The historical executable's bytes are unchanged, so previously verified
artifacts from that producer keep their existing provenance. Once the
current frontend is available, the maintained recipe must read the original
current source and use its own argument-boundary rules.
