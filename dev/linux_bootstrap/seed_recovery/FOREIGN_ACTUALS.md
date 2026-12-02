# Fixed foreign scalar projections in the historical recovery hop

The pinned 2026-10-25 frontend rejects this current parser call while checking
the numeric argument:

```text
scan\prefix_indent := lm_p0_indent_tab_column(scan\prefix_indent)
```

The generated ABI declares `LmP0LayoutScan.prefix_indent` as `size_t`, and the
callee accepts `size_t`. The old frontend reports `assignment value has unknown
type`, `atom=scan`, at the argument. A cast around the returned value does not
resolve that earlier argument check.

`foreign_actuals.project(text, source_path)` supplies an explicitly typed
actual to the historical producer:

```text
scan\prefix_indent := lm_p0_indent_tab_column((cast: (size_t) scan\prefix_indent))
```

The cast preserves the field's declared scalar type. The generated machine
body reads the field once into a `size_t` temporary and passes that value to
the existing function; its result is assigned to the existing field.

## Projection contract

Call the helper before `seed_spelling.normalize`, with the staged
`src/l2src/p0_parser.lm2` path. The helper reads the generated
`src/l1src/p0.h.lm1` beside it and records that ABI file's SHA256. It verifies
exactly one declaration of each selected record and exactly one matching scalar
field inside that record.

The next parser retry reached the same refusal at the fifth argument of
`lm_p0_layout_scan_prefix(..., scan\scan_index)` on source line 1319. A bounded
inventory then examined all 309 source functions and 1149 internal call
occurrences in the pinned parser. It found 31 whole direct field actuals,
all with an explicit `size_t` formal and the same `size_t` field in the generated
ABI. No direct-field candidate had an ambiguous binding or different scalar
type. There were no additional direct-field actuals hidden only by parentheses.

Only source SHA256
`51b2bca31b1ad8be102b9596953db9e305b97cc10f4aad63945621dcc62684fd`
is admitted. `foreign_actuals_contract.json` fixes the original 31 argument
locations, containing the caller, callee, argument index, formal declaration,
record binding declaration and field type for each. Reviewed extensions add
three pointer offsets, 25 nested scalar actuals, and one sum of two `size_t`
fields, described below. The complete current contract contains 60 sites and
23 distinct scalar or intermediate-pointer ABI premises. The helper pins the
contract's own hash, verifies its source excerpts and ABI premises, and does
not discover new sites when applied.

The receipt contains the source/output/contract hashes, original byte offsets,
before and after text, every ABI premise with its hash, and the exact diff. All
other bytes and the line count are preserved; reverse application reconstructs
the original source exactly. An unexpected parser version, changed source text,
different field type or altered declaration is refused. Other source filenames
return unchanged text and an empty receipt.

All entries below are `size_t`; line numbers refer to the pinned canonical
source. Two field entries on one line are two separate argument expressions.

| ABI field | Source lines |
| --- | --- |
| `LmP0LayoutScan.prefix_indent` | 776 |
| `LmP0LayoutScan.scan_index` | 1319 |
| `LmP0LayoutScan.token_line` | 1477, 1479 |
| `LmP0LayoutScan.fence_count` | 1477, 1479 |
| `LmP0FenceScan.line` | 1939, 1941, 1956, 1958, 2026, 2028 |
| `LmP0FenceScan.scan_index` | 1951, 1981 |
| `LmP0FenceScan.scan_start` | 1997, 1999 |
| `LmP0FenceScan.fence_count` | 1997, 1999 |
| `LmP0FieldParseLoopFrame.probe_row` | 4887 |
| `LmP0DisabledScan.line` | 5891, 5893, 5953, 5964, 5982, 5990, 6497 |
| `LmP0DisabledScan.header_line` | 6126 |
| `LmP0DisabledScan.header_column` | 6126 |
| `LmP0DisabledScan.offset` | 6497 |
| `LmP0Document.source_length` | 6426 |
| `LmP0Text.length` | 8062 |

## Three pointer arithmetic offsets

After the 31 argument sites were handled, the parser reached the same missing
scalar metadata at `event\text := (source + scan\content_start)` on source
line 2011. The old seed reported a reference where a number was asked. The
record declares `content_start` as `size_t`, and `source` is an explicitly
declared pointer to char. Giving the offset its existing scalar type admits
the original pointer arithmetic:

```text
event\text := (source + (cast: (size_t) scan\content_start))
```

The fixed pointer-offset inventory contains exactly these three expressions:

| Source line | Original pointer expression | Declared offset |
| ---: | --- | --- |
| 2011 | `source + scan\content_start` | `LmP0FenceScan.content_start: size_t` |
| 5733 | `source + event\offset` | `LmP0StreamEvent.offset: size_t` |
| 6485 | `source + m\header_offset` | `LmP0DisabledScan.header_offset: size_t` |

For each site the contract retains the complete pointer expression, the scalar
offset, its record binding and the explicit `char@` source binding. The helper
checks that the selected bytes are exactly the right operand of that original
pointer-plus-field expression. The cast does not alter the base pointer,
operator, grouping, target field or number of field evaluations.

## Nested scalar arguments and one scalar sum

The parser then reached the same argument-type refusal at source line 2892:

```text
lm_p0_set_diagnostic(document, 6, value\span\line, value\span\column, ...)
```

The whole-parser census was extended to paths with multiple members. It found
25 whole, uncast nested scalar actuals. Every root has an explicit
`c.LmP0Node@` declaration, `LmP0Node.span` is `@: LmP0Span span`, and the leaf
is either `size_t: line` or `size_t: column`. The callee formal is also
`size_t`. The helper verifies every step of that pointer chain before wrapping
the complete scalar read in its existing scalar type.

| Nested actuals | Source lines |
| --- | --- |
| Both `value\span\line` and `value\span\column` | 2892, 7201, 7206, 7214, 7218, 7222 |
| `p0_node\span\line` as `head_line` | 6983 |
| Both `prior_node\span\line` and `prior_node\span\column` | 7234 |
| Both `last_question\span\line` and `last_question\span\column` | 7238 |
| Both `p0_node\span\line` and `p0_node\span\column` | 8276, 8281, 8291, 8298 |

The same census found exactly one uncast composite scalar argument: the fourth
argument of `lm_p0_wrap_fields_from_line` on line 6983. It passes
`p0_node\span\offset + p0_node\span\length` to the `size_t` formal
`inline_event_end_offset`. Both leaves are declared `size_t`. A separate tiny
fixture reproduces the old refusal for this sum and proves that the explicit
`size_t` conversion around the unchanged sum admits the original operation:

```text
(cast: (size_t) (p0_node\span\offset + p0_node\span\length))
```

The contract preserves the full original expression, both operand ranges,
their complete ABI chains, the original `+`, and the callee formal. The helper
checks all of these premises. The generated C retains the same addition of
the two `size_t` fields and then passes the value through a `size_t` temporary;
the narrow executable also checks unsigned wraparound cases.

This helper changes only the transient recovery input. The maintained source
and compiler checks remain unchanged. Assignment targets, addresses, pointer
actuals and sites outside the fixed contract are untouched. Any later blocker
needs its own reviewed premise; this is not a general insertion of casts into
foreign field reads.

## Narrow evidence

The two-function fixture uses the same five generated predefs as `p0_parser`:
`p0.h.lm1`, `p0_own.h.lm1`, `p0_text.h.lm1`, `p0_scan.h.lm1` and
`lmx_language_words.h.lm1`. It retains the original indentation helper and a
caller with the same `LmP0LayoutScan` pointer argument.

| Fixture variant | Historical frontend result |
| --- | --- |
| Original foreign-field actual | Located unknown-type refusal |
| Cast only around helper result | Same refusal at the actual |
| `size_t` cast around actual | Accepted |
| Cast actual and result | Accepted |
| Read field into a declared `size_t` local, then call | Accepted |
| Pass literal `8U` | Accepted |

The accepted actual-cast output was translated by the frozen B0 into C,
along with its recursively required generated ABI headers. Strict GCC C99
compilation with optimization and strict aliasing passed. The executable
checked nine inputs: 0, 1, 7, 8, 15, 1023, `SIZE_MAX/2+1`, `SIZE_MAX-8`, and
`SIZE_MAX`. Each result matched the existing unsigned indentation formula;
a byte comparison of the complete record verified that every other field
and padding byte retained its original contents.

The initial investigation receipts and exact fixture sources are under
`build/linux_seed_foreign_field_probe02/`: `receipt.json` contains frontend
commands and outcomes, `projection-receipt.json` records the guarded source
projection, and `c-receipt.json` contains B0/C compile/run commands and hashes.
The ABI hash used for this witness was
`1751fd855c7fb70ab3753b1e82a645826708a5f169c675a9211be93f5a24ee09`.

The original call-argument inventory and review table are under
`build/linux_seed_foreign_field_inventory01/`. The pointer-offset inventory,
combined projection receipt and complete diff are under
`build/linux_seed_pointer_offset_inventory01/`. That earlier 34-site revision
covered 18 ABI premises, including refusal of changed source and wrong field
types, and produced SHA256
`7604f0a2e2014d3af42c5fcc45daac2f7f9826889b5feabca46abe2996394172`
before ordinary seed spelling normalization.

All three pointer-offset forms were also tested as small standalone functions
with the same ABI predefs: the original expressions reproduce the refusal,
and the offset casts are accepted. Their actual generated L1 and C were
compiled with the same strict flags. For each function the executable checked
seven offsets in a 128-byte array, including the valid one-past pointer. Stored
and returned addresses were exact, input records remained unchanged, and byte
comparisons verified that the output record changed only its intended pointer
field. Those receipts and generated sources are under
`build/linux_seed_pointer_offset_probe01/`.

The nested census and its exact review table are under
`build/linux_seed_nested_actuals_inventory01/`; `sum.json` records the separate
composite-actual premise. Independent review confirmed all 25 whole paths and
the one sum. `build/linux_seed_nested_actuals_probe02/receipt.json` records the
real historical L2 translation, B0-generated C and strict C compile/run for
the nested line, column and sum forms. The original whole path and original
sum each fail at the old argument check; their explicit scalar forms pass.
The executable checks nine values including the high bit and `SIZE_MAX`,
and verifies that neither the `LmP0Node` nor its `LmP0Span` bytes change.

The complete 60-site scalar projection has SHA256
`1fe4face5ec561f3260a8e3a64321eeaa88f7a05aab2008111b084487992b9f5`
before spelling normalization. Combining it with the 12 separately reviewed
pointer-difference changes gives 72 edits and SHA256
`a288b8d59bcd78d8883801926c2d652660bc21a7df71019f17cac01b699076be`.
See `POINTER_DIFFERENCE.md` for that distinct operation and its stable generated
L1 helpers.

The narrow witnesses prove these scalar identity projections; they are not
acceptance of the full parser or frontend generation.
