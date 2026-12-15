# Reviewed frontend foreign scalar actuals

`frontend_foreign_actuals.project(text, staged_path)` prepares nine explicit
same-type casts for one historical seed hop. Run it on a **staged, unchanged**
current `.lm2` input, before `seed_spelling.normalize`. It returns `(text, note)`
and writes no files. Other source basenames return the original text and `{}`.
This helper does not replace the current compiler or alter its inference rules.

`frontend_foreign_actuals_inventory.json` pins the complete SHA-256 of each of
the four selected modules, plus byte ranges for each actual, its callee's
formal declaration and its record variable declaration. The helper also pins
the inventory file itself. Any unreviewed source or inventory version refuses.

| Module | Source line | Actual | Proven scalar |
| --- | ---: | --- | --- |
| `l2_frontend_emit.lm2` | 6621 | `site\method` | `int` |
| `l2_frontend_emit.lm2` | 13448 | `declaration\candidate_count` | `int` |
| `l2_frontend_emit.lm2` | 15202 | `site\data_target_ns` | `int` |
| `l2_frontend_emit.lm2` | 15206 | `site\data_oi` | `int` |
| `l2_frontend_lower.lm2` | 20409 | `declaration\candidate_count` | `int` |
| `l2_frontend_lower.lm2` | 21631 | `operand\schema` | `int` |
| `l2_frontend_resolve.lm2` | 3132 | `name\length` | `size_t` |
| `l2_frontend_resolve.lm2` | 3246 | `head\as\frame\head\length` | `size_t` |
| `l2_frontend_values.lm2` | 3519 | `t\length` | `size_t` |

The `operand` record is held by value; the other roots are record pointers.
The nested path follows `LmP0Node.as → LmP0NodeAs.frame → LmP0Frame.head →
LmP0Text.length`. All intermediate pointer declarations are checked too.

For every selected input, the helper reads the corresponding generated L1
declarations from that input's own `STAGE/src/l1src/p0.h.lm1` and/or
`STAGE/src/l2src/l2_application.h.lm1`. It checks each exact record/field
declaration and that the final field type equals the callee's scalar formal.
It records the paths and actual SHA-256 of those ABI files. It never reads ABI
data from the repository as a fallback. The inventory contains the reviewed
stage's ABI hashes for comparison; harmless changes elsewhere in a header do
not substitute for the mandatory field checks.

Only the complete member actual is wrapped, for example
`site\method` becomes `(cast: (int) site\method)`. There is no conversion of
numeric width or signedness, arithmetic rewriting, reassociation, duplicated
evaluation, generic field-name matching, or inferred cast from the receiving
type alone. The note contains an exact patch and proves byte-for-byte reversal
outside these ranges and unchanged newline count.

## Census and boundary

A read-only scan of the fourteen maintained frontend modules, resolving
internal call names against their function declarations, found these nine
uncast direct numeric member actuals. The same scan found 1,144 already
outer-casted arguments containing member paths. Seven typed pointer
dereferences, four expressions containing nested calls, and 51 uncast arguments
to the raw `c.*` door were excluded; they are not this defect's direct internal
member-actual shape. No `ullong` member actual or const scalar formal added
another site.

An additional scan of the first standalone closure covered the five
`l1_backend*.lm2` modules and `l2_copy_uses.lm2`, `l2_receiving_source.lm2`,
`l2_consumer_uses.lm2`, and `l2_libc.lm2`: 208 distinct function definitions,
no additional direct uncast internal scalar member actuals. Nine matching
member-containing arguments were already casted; three uncast cases were at
the raw `c.*` door. No inventory slot was added for these nine modules.

In the frozen `snapshot_722b03` source, `l2_predef_file_has_type` records that a
struct/fnptr name exists, not a typed table of its fields. Foreign member paths
deliberately retain an opaque C contract; the surrounding C compiler checks
their representation. The current `pdx_walk` similarly indexes declaration
names/kinds. A general field-typing repair would add a compiler mechanism,
whereas this projection supplies nine independently verified source contracts
for the single recovery hop. The maintained source remains unchanged.

## Checks actually performed

The four pinned modules were projected in a private stage copied from the
current generated ABI. All nine changes reversed exactly, with unchanged line
counts. Modified source text, differing staged bytes, a changed ABI scalar
(`candidate_count` changed from `int` to `size_t`) and a missing staged ABI
were refused. An unrelated module remained unchanged.

Three tiny source probes also used the pinned historical frontend
`snapshot_722b_trace02/l2trans-trace-O2`, SHA-256
`32ca2771bda47f39607f22a178bd10b9b03d52eb7189918a55065d6edf62cf5f`:
an `int` field through a record pointer, an `int` field in a by-value record,
and the nested pointer path ending in `LmP0Text.length`. All three uncast
versions were refused; all three explicit same-type versions translated.
Their actual generated L1/C was compiled and executed. Five signed samples
included `INT_MIN`/`INT_MAX`; four `size_t` samples included the high bit and
`SIZE_MAX`. The pointer-record probe also checked unchanged record bytes.

The detailed temporary receipts are
`build/linux_frontend_actuals_projection_4508f7cx/receipt.json` and
`build/linux_frontend_actuals_probes_lc7cpsa6/receipt.json`. These probes contain
no whole-frontend translation or substitute implementation of the functions
being generated.

This inventory is not a claim that a complete frontend or runtime generation
has passed. The coordinator owns that build and the return to the unmodified
builder/current frontend after recovery.
