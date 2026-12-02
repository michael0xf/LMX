# Pointer differences in the historical recovery hop

The pinned `722b30dce0a9c71027494dffa232bb2bbf60c8a8` machine producer
rejects pointer-minus-pointer expressions while checking a numeric result.
The maintained frontend has a later implementation of this operation. The
recovery projection bridges this particular old-producer limit without changing
the maintained parser, compiler, runtime ABI, or source algorithms.

## Exact scope and semantics

`pointer_difference_inventory.json` records original UTF-8 byte ranges, source
SHA-256 values, operand declarations, and the existing outer conversion for:

| Maintained module | Source lines | Pointer element type | Existing result conversion |
| --- | --- | --- | --- |
| `p0_parser.lm2` | 2234, 6009, 6722, 6732 | `char` | `size_t` |
| `p0_parser.lm2` | 5964, 5982, 5990, 6008, 6674, 6702, 6713, 6731 | `char`, computed right pointer | `size_t` |
| `l2_frontend_emit.lm2` | 19361 | `L2ApplicationActual` | `int` |
| `l2_frontend_lower.lm2` | 12518, 12553, 13787, 16391, 21395, 21414 | `L2ApplicationActual` | `int` |

The inventory itself is hash-pinned by `pointer_difference.py`. A different
source hash, source excerpt, declared pointer type, ABI premise, or helper file
fails before translation. Other modules receive no pointer-difference changes.
This is a fixed inventory, not a rewrite of every minus expression.

Only the inner expression changes. For example:

```text
(cast: (size_t) (pointer - begin))
```

becomes:

```text
(cast: (size_t) (c.lmx_recovery_char_ptrdiff(pointer, begin)))
```

The explicit L1 helper contains the original operator:

```text
fn: lmx_recovery_char_ptrdiff (const: @(char left); const: @(char right)) ptrdiff_t
    return: left - right
end: lmx_recovery_char_ptrdiff
```

The record helper has the same body and parameters of type
`const L2ApplicationActual *`. The real L1 backend generates the C body. There
is no handwritten replacement C implementation. Both helpers return signed
`ptrdiff_t`; the original caller's `size_t` or `int` conversion remains outside
the call. The record form therefore measures elements using the complete
current generated record layout. No address is converted to an integer and no
byte distance is substituted for a record-element distance.

The computed right pointer is exactly `(source + line_start)`. Both `text` and
`source` are explicitly declared char pointers and `line_start` is an explicit
`size_t` local in the containing method. The inventory verifies all three
declarations and the original grouped pointer-addition range. The projection
passes that original group directly to the same char helper:

```text
c.lmx_recovery_char_ptrdiff(text, (source + line_start))
```

The existing outer `size_t` conversion and any following `+ 1U` remain in
place. A complete census of the pinned P0 parser examined all 189 minus tokens
in expressions, excluding the `---` block terminators. It identified these
12 pointer differences; the remaining expressions use scalar values, indices,
or unary minus. The earlier four-site inventory covered only simple named
operands and was incomplete.

All selected operands are declared pointer reads, the pure pointer addition
above, or the existing cast of `arguments\actuals`. They have no side effects.
The original requirements for
valid subtraction within one array object, including its one-past pointer,
remain the requirements of the helper operation.

## Generated support and include closure

The generated ABI comes from the **same stage** as the source input. The
projector verifies `LmP0Document.source` as `@: char source` and its
`source_length` as `size_t`. For the record form it additionally verifies a
complete `L2ApplicationActual` record and
`L2ApplicationActuals.actuals` as `@: L2ApplicationActual actuals`. The receipts
contain the ABI file hashes and the complete record body hash used for element
scaling. These checks do not invent a host-independent record size.

`materialize_support(note)` writes, or verifies exact existing bytes of:

```text
STAGE/src/l2src/lmx_recovery_char_ptrdiff.lm1
STAGE/src/l2src/lmx_recovery_actual_ptrdiff.lm1
```

It writes only the helper needed by that module and refuses mismatching
existing files. Every generated module uses the same stage-relative predef
spelling for a helper. The L1 aggregate therefore imports each body once,
even when several frontend modules use it. These are recorded generated
recovery inputs. They are not added to the maintained source manifest.

All original source predefs remain unchanged. The projector returns one
`prelude_lines` entry for the needed helper; the adapter emits that directive
before its `# Recovery part` marker. The receipt records both the prelude's
joined line and the original part's `first_joined_line`. The original source
retains its line count. An explicit prefix is necessary: the old producer does
not accept multiple paths in one L2 predef, and replacing an original header
predef with a body-only helper would omit that header from generated public
headers.

The subsequent maintained-frontend regeneration consumes the original source
and removes these recovery helper dependencies. The final kit assembler must
collect the actual generated closure for the generation being packaged; it
must neither fabricate these helpers nor silently omit a surviving dependency.

## Composition with the other pinned projections

The adapter passes the **same original text** to each projector:

```python
_, p0_note = foreign_actuals.project(original, source_path)
_, frontend_note = frontend_foreign_actuals.project(original, source_path)
_, ptrdiff_note = pointer_difference.project(original, source_path)
received, combined = pointer_difference.combine_projections(
    original, [p0_note, frontend_note, ptrdiff_note])
support = pointer_difference.materialize_support(ptrdiff_note)
projected, spelling = seed_spelling.normalize(received, str(source_path))
```

`combine_projections` requires each note's original hash and byte-range premise,
rejects overlapping ranges, applies the edits once, and reverses them to prove
that all other bytes and the number of lines remain unchanged. Feeding the
result of one projector into another SHA-pinned projector is invalid.

For the current inputs, the combined change counts are 72 in P0 parser
(31 direct and 25 nested scalar actuals, one scalar sum, 3 scalar pointer
offsets, 12 pointer differences), 5 in
frontend emit, and 8 in frontend lower. The prelude does not count as an edit to
the original source.

## Reproduce the small executable witness

Run from the repository root after the historical producer and current ABI
stage have been generated. The output directory must not already exist.

```sh
python3 dev/linux_bootstrap/seed_recovery/probe_pointer_difference.py \
  --producer build/linux_seed_recovery/snapshot_722b_trace02/l2trans-trace-O2 \
  --backend build/linux_seed_recovery/snapshot_722b03/l1trans \
  --abi-root build/linux_bootstrap_stage_01/src \
  --out build/linux_seed_ptrdiff_witness
```

The witness first requires the unprojected expression to fail with the observed
reference/numeric diagnostic. It then translates two small modules with the
real `--header` route, translates their aggregate and its actual included
headers with B0, and compiles that generated C with the strict portable C
diagnostic gates. The executable checks positive, zero, negative and one-past
differences, both original result conversions, and a record whose size exceeds
one byte. It separately reproduces the refusal of the computed right pointer,
then checks the accepted form with its original grouped addition and following
`+ 1U`, including unsigned wraparound after a negative signed difference.
The aggregate is also checked for exactly one definition of each
helper despite both modules using it.

Success is `PTRDIFF_TYPED_GENERATED_AGGREGATE_PASS` and `result: PASS` in
`receipt.json`. The receipt records actual commands, tool and ABI hashes,
generated artifacts and logs. This proves the narrow translation bridge; it
does not by itself prove that the entire current frontend or hosted runtime
has completed its build.

## Actual P0 parser checkpoint

After the full 12-site pointer-difference inventory and the 60 scalar
projections were combined, the real P0 parser translation completed all 310
methods. The terminal adapter receipt is
`build/linux_bootstrap_stage_01/recovery-logs/p0_parser-gqaq_fjz/receipt.json`
(the outer command receipt is `parser-retry06.json` in that stage). The producer
returned zero, all recorded inputs retained their original hashes, and its
process group was reaped. The actual outputs were:

| Output | Bytes | SHA-256 |
| --- | ---: | --- |
| `p0_parser.h.lm1` | 3546 | `f022eb6eecdca28080eaa376637b6970ddaa5cb650d502ba5dca731d6a3f7979` |
| `p0_parser.lm1` | 1117603 | `edeb9087ef8398bea169fa93ac99788de7c45d135b8a13e7e8a406b926242015` |

A separate witness copied the actual eight-file L1 dependency closure into
`build/linux_p0_parser_c_gate01/`, translated it with the real B0, generated
the six headers actually included by its C, and passed strict C99 compilation
to an object. Its `receipt.json` records the commands, hashes and unchanged
stage inputs. GCC reported no errors under the four fatal declaration and
pointer-type gates; its 16 warnings were unused parameters or variables.
No stage file was modified by this witness.

This checkpoint establishes that the actual generated parser passes both
translation and the C compilation gate. It does not claim execution of the
whole frontend, graph regeneration, runtime acceptance, or the project suite.
