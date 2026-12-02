# Exact scalar types in the historical recovery hop

The frozen `722b30dce0a9c71027494dffa232bb2bbf60c8a8` frontend does not
lower a native `ullong` formal or local. Its primitive value-code table covers
`int`, `char`, `size_t`, `unsigned`, `ulong` and `void`; adding the current
`primitive.description` table does not implement another value code. The first
observed refusal was the `ullong@` output formal of
`lm_compiler_num_value_span` in `l2_frontend_helpers.lm2`.

The recovery preserves the C99 kind **`unsigned long long`**, including its
unsigned arithmetic and pointer type. It does not use `ulong`, `size_t`, a
fixed-width alias, or a platform-specific equality of storage sizes.

## Bounded source projection

`scalar_aliases_inventory.json` contains the independent census of all 28 raw
P0, frontend and backend modules. Outside comments, strings and quoted names,
the only native aliases missing from the frozen value-code table are:

| Spelling | Actual uses | Recovery action |
| --- | ---: | --- |
| `ullong` | 90 | Project the recorded type positions to `c.LmxRecoveryUllong`. |
| `uchar` | 12 casts | Preserve them. The frozen compiler already uses and supports these casts. |

The census also records 29 existing `c.long` and 13 existing `c.uchar` type
uses. Those explicit C-door types are retained.

The 90 `ullong` sites are 26 local declarations, three pointer formals, one
by-value formal and 60 casts. They occur in exactly five pinned modules:
core 10, emit 27, helpers 24, lower 27 and resolve 2. Of the 26 locals, 24
already initialize from `(cast: (ullong) 0)`, one initializes from
`(cast: (ullong) 1)` and one has no initializer. The projection leaves every
initializer, value expression and declaration boundary intact. It does not
initialize the bare local.

`scalar_aliases.project(original_text, staged_path)` verifies source bytes,
the current primitive-table hash, inventory positions and the complete lexical
set of raw `ullong` tokens. It returns original-byte edits, their reversible
diff and one generated predef dependency:

```lmx
type: LmxRecoveryUllong unsigned long long
```

The source template is `lmx_recovery_scalar_types.h.lm1`. Its stage-relative
name is `l2src/lmx_recovery_scalar_types.h.lm1`. The maintained `bld_headers`
scan of `.h.lm1` files generates its C header. The projector never writes a
canonical source. `materialize_support(note)` creates the exact template in a
stage or verifies identical existing bytes; it refuses to overwrite a
different file.

All independent projections receive the original module. Their disjoint
ranges are combined once, before spelling normalization. Recovery predefs
are separate from the projected body and its SHA. The check in
`build/linux_seed_recovery/scalar_alias_projection_01/receipt.json` verifies
all 90 sites together with the existing foreign-actual and pointer-difference
projections, and rejects a changed source.

## Isolated producer adjustment

`prepare_scalar_seed.py` copies the completed frozen snapshot into a new
directory. It changes **only `l2_struct_local`** before adding diagnostic
trace calls:

- The exact generated name `c.LmxRecoveryUllong` is admitted only while
  `l2_here_mi >= 0` and `l2_m_machine(l2_here_mi) != 0`.
- This scalar uses the existing foreign by-value local route, which already
  emits typed declarations, initializers, loads, assignments and addresses.
- All other names retain the original classifier checks. The numeric type
  codes, conversion tables, arithmetic lowering and graph rules are unchanged.

The current compiler's `lm_compiler_struct_local` already uses this machine
scalar route. The recovery change is limited to the one generated type name
needed by the measured sources. The actual 25 initializers are constant
casts, so the recovery does not require a new initializer-evaluation emitter.
The bare declaration is still emitted without an initializer.

The exact source diff, input hashes, generated C hashes, commands and binary
hash are recorded. Generated C is not edited. Compilation retains the strict
C99 diagnostics used for the original frozen seed and adds the same explicit
`-O2 -fno-strict-aliasing` settings as the earlier optimized recovery producer.
The executable is named `l2trans-recovery-scalars-O2`; it is **not** the
current frontend.

## Reproduce

Run from the repository root, choosing new output directories:

```bash
python3 dev/linux_bootstrap/seed_recovery/probe_historical_machine_seed.py \
  722b30dce0a9c71027494dffa232bb2bbf60c8a8 \
  --normalize-pointer-truth --out build/recovery-frozen

python3 dev/linux_bootstrap/seed_recovery/prepare_scalar_seed.py \
  --base build/recovery-frozen --out build/recovery-scalars --build

python3 dev/linux_bootstrap/seed_recovery/probe_scalar_aliases.py \
  --stage build/linux_bootstrap_stage_01 \
  --producer build/recovery-scalars/l2trans-recovery-scalars-O2 \
  --b0 build/recovery-frozen/l1trans \
  --out build/recovery-scalars-probe
```

The final command reads the stage's canonical helpers, primitive/convert
tables and generated `l1src/p0.h.lm1`. It creates a private witness; it does
not alter the stage. The stage must already contain those source inputs and
the declaration producer's P0 ABI. See the enclosing Linux bootstrap recipe
for preparing that stage. No prior frontend translation is needed for this
witness.

The scripts do not require `optimize-receipt.json`, an existing optimized
binary, or a historical absolute workspace path. The first command needs the
pinned commit's Git objects. The second requires the first command's
successful frozen-snapshot receipt and exact normalized historical source.

## Observed evidence and remaining boundary

The built producer is recorded at
`build/linux_seed_recovery/scalar_seed_trace_02/receipt.json`, with executable
SHA-256 `b0e76efe828daecbc53662df2e5bbb7fbcac5b7a7184fc62c99a3952af817fb4`.
The source-only classifier patch precedes trace instrumentation and changes
the normalized historical source hash from
`4dba97dc5c6c1fdeaa7bc0c295d0be705498712cf9333d45132cd8d3f814b314` to
`63a375105c1102cca680301f39f1eb99133a99e1ec5cdf44c33cce015eba631b`.

`build/linux_seed_recovery/scalar_alias_actual_05/receipt.json` records
`ACTUAL_NUMERIC_SPAN_AND_ULLONG_C_KIND_PASS`. The exact current
`lm_compiler_num_value_span` body, its current tables and small typed ABI
witnesses passed this chain:

1. Recorded type and spelling projection.
2. The isolated historical machine producer.
3. The frozen B0 to generate C and headers.
4. Strict GCC compilation and execution with exit zero.

The executable checks decimal and hexadecimal `ULLONG_MAX`, the high unsigned
bit, overflow refusal, invalid text, pointer stores, arithmetic and `sizeof`.
The C caller passes an actual `unsigned long long *`, so substituting
`unsigned long *` would fail the incompatible-pointer diagnostic even on a
platform where both have equal sizes. It also checks that the bare local's C
declaration gained no initializer.

This is a **single recovery hop**, not evidence that the full current
frontend or runtime has already built. Once the current frontend is
available, the maintained recipe must regenerate from the original current
sources and discharge the broader bootstrap checks. No scalar projection
belongs in the maintained compiler or language documentation.
