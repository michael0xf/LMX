# Historical machine seed recovery

This directory records the source-only recovery experiment for the new Linux
bootstrap. It does not replace the current compiler or declare current LMX
semantics implemented by the historical frontend.

## Proven starting point

The first committed monolithic frontend with `--machine` is commit
`722b30dce` (2026-10-25). The full revision and the ten exact source inputs,
including Git blob identifiers and SHA-256 values, are in `seed_inputs.json`.
The preceding candidate `d0dc3de9b` builds but has no `--machine` switch.

The old frontend has one C99 defect: an integer boolean receives the `char *`
result of `l2_convert_hit`. The staged historical L1 input explicitly compares
that result with zero. `historical_pointer_truth.patch` is the complete repair;
the original Git source remains unchanged. Strict compiler diagnostics are
retained, including the four project's `-Werror` guards. Generated C is never
edited to pass the compiler.

To repeat the experiment with the history object already present:

```sh
python dev/linux_bootstrap/seed_recovery/probe_historical_machine_seed.py \
  722b30dce --normalize-pointer-truth \
  --out build/linux_seed_recovery/another-new-directory
```

The runner builds the original C seed, translates the historical frontend and
libc, produces their actual header dependencies, compiles the frontend, and
executes a machine module returning `41 + 1`. The recorded run
`build/linux_seed_recovery/snapshot_722b03/receipt.json` has status
`HISTORICAL_MACHINE_SEED_PASS`. It uses no runtime objects, Windows binaries,
vendor library, download, or source checkout mutation.

The final bootstrap package can include only the ten files in the manifest,
the explicit patch and its license, rather than the complete Git history or
the wider historical sandbox extracted by this investigation runner.

## One-hop input spelling

The historical frontend predates the current pointer spelling and `:=` token.
`seed_spelling.normalize` produces a separate intermediate source and a receipt.
It changes only these forms:

| Current raw machine input | Historical seed input |
| --- | --- |
| `char@: buffer` | `@: buffer char` |
| `char@@: arguments` | `@@: arguments char` |
| `const: (c.Record@: record)` | `const: (@: record c.Record)` |
| return type `char@` | return type `@: char` |
| `(cast: (char@) value)` | `(cast: (@: char) value)` |
| `sizeof(char@)` | `sizeof(@: char)` |
| `(cast: (@) value)` | `(cast: (@: void) value)` |
| `(cast: (const: @@) value)` | `(cast: (const: @@: void) value)` |
| `sizeof(@)` | `sizeof(@: void)` |
| function result `@` / `@@` | function result `@: void` / `@@: void` |
| `buffer[index] := value` | `buffer[index]: value` |

The historical L2 declaration puts the **name before the base type**, unlike
the historical L1 spelling. The space before a converted assignment colon must
also be removed; otherwise the old parser rejects indexed assignment heads.

The projection tokenizes quoted strings, characters, quoted names and comments
and preserves their exact content and order. It preserves line counts and
records each edit with UTF-8 byte offsets, source/projected SHA-256, and the
before/after text. Unsupported or ambiguous pointer declaration shapes and
unclosed quotes cause an error. Current canonical files are never overwritten.

Bare pointer type projection is restricted to the type group of `cast`, a plain
unqualified `sizeof` type operand, and a function result on its signature line.
The pointer depth and any supported cast/result `const` qualification are kept.
Address expressions such as `@p`, `@ p`, `(@ p)` and `@ c.value` are unchanged.
Bare declarations/formals such as `@: p` already work in the frozen frontend
and remain unchanged too. Existing explicit historical `@: T` type forms are
not projected again. Every added void leaf has its own receipt kind:
`bare_pointer_cast_type`, `bare_pointer_sizeof_type`, or
`bare_pointer_result_type`.

The older producer's `c.sizeof(@: void)` and `sizeof(const: @: void)` are not
accepted. The projection therefore refuses the corresponding current bare
forms explicitly; it does not silently replace their contracts with another
operation. These forms were not found in the current bootstrap inputs.

The executed witness `build/linux_seed_recovery/bare_pointer_02` starts with
current spellings, runs `normalize`, translates eight machine functions through
the historical frontend and L1 compiler, and compiles and executes strict C99.
Single, double and triple void-pointer casts/results, single and double const
pointer casts/results, the three plain pointer `sizeof` operands, unchanged
bare formal/local places and `free` through the projected void pointer all
passed. `execution.json` records `PROJECTED_BARE_POINTER_MACHINE_C_PASS`; the
source, projection and edit receipt are beside it. Six small Python boundary
checks also pass in `test_seed_spelling_bare.py`.

## Executed current-source witness

`build/linux_seed_recovery/current_text_06` contains the current `text.lm2` and
POSIX `os_file_open.lm2`, projected only as above, with current `convert.lm2`
and `primitive.lm2` tables. The historical frontend produced the machine L1
and header, its L1 seed produced C, and strict C99 compilation and execution
passed. The execution checks a bounded byte copy containing `:=` and `@`,
string concatenation, and a zero-length copy with a terminating NUL.

The old frontend permits directives and exported machine functions in its
primary input only. For this witness the ordered projected inputs are joined
into one primary source, with original source hashes and starting lines in
`projection.json`. This is a temporary seed input. The normal separate source
list must be used again once the current frontend has been built.

The current frontend must regenerate and validate the resulting bootstrap
components before they can become the ordinary working compiler bundle.

## First primitive profile for the current standalone frontend

The frozen frontend has no `--primitive-profile`. Current P0 needs
`lmx_language_words`, which in turn reads exactly four declarations from that
generated unit: `count`, `names`, `cells`, and `c_names` (with the common
`lmx_primitive_profile_` prefix). This is a data dependency before the current
frontend can produce the complete profile itself.

`primitive_profile.py` supplies only that first data prefix. Its API is
`project(source_text, source_path) -> (l1_text, receipt)`. It reads the literal,
rectangular `primitive.description` source table and follows the current
`lm_compiler_emit_primitive_profile` prefix algorithm exactly: row count,
NUL-separated class names, literal cell flags, and NUL-separated C-door names.
A C-door name is present only for a cell row whose spelling is one ASCII C
identifier; multiword spellings have an empty entry. The C-string encoder uses
the same three-digit octal byte escapes as `lm_compiler_emit_cstr`.

The helper pins the relevant current producer functions in
`primitive_profile_contract.json`. It refuses changed producers, nonliteral
cells, unknown syntax, duplicate class names, missing required columns or
builtin rows, and unsupported escapes. Its receipt includes the source hash,
producer hashes, original row locations, every selected value and the output
hash. It does not generate scalar access callbacks, runtime profile rows, a
replacement compiler table implementation or fictional ABI data.

```sh
python dev/linux_bootstrap/seed_recovery/primitive_profile.py project \
  selfbuild/src/l2src/primitive.lm2 \
  build/linux_seed_recovery/primitive-prefix/lmx_primitive_profile.lm1
```

The initial table has 35 rows, with payloads of 188 name bytes, 35 flag bytes and
234 C-name bytes. The executed witness in
`build/linux_seed_recovery/primitive_prefix_01/execution.json` translated this
prefix through the historical L1 compiler, compiled it with the strict C99
guards, and read all 35 records from the native data. Names, flags and C-door
names survived the NUL-containing string encoding exactly.

That witness does **not** discharge the required current-producer comparison.
After the current frontend is executable, invoke its ordinary
`--primitive-profile` on the same unmodified source and then run:

```sh
python dev/linux_bootstrap/seed_recovery/primitive_profile.py verify \
  path/to/recovery/lmx_primitive_profile.lm1 \
  path/to/canonical/lmx_primitive_profile.lm1 \
  --receipt path/to/primitive-prefix-comparison.json
```

The API equivalent is `verify_prefix(recovery_text, canonical_text)`. It checks
the exact first four declarations, including byte escaping, and requires the
canonical output to continue into its full profile. Only a successful actual
current-frontend command together with `CANONICAL_PRIMITIVE_PREFIX_MATCH`
closes this recovery step. Runtime and later stages use the complete canonical
output, never the four-declaration recovery prefix.

## Explicit initial runtime recipe

The current standalone frontend has the ordinary P0 machine route; `--graph`
belongs to the frontend hosted by a runtime. The normal runtime recipe already
requires that hosted route for `lmx_clock`, `lmx_process_deadline`, and
`lmx_schedule`. Initial recovery therefore uses one separately named P0 runtime
step before it can enter the normal hosted chain.

`seed_runtime_recipe.py` has two small source-projection APIs:

```python
project_build(source_text) -> (projected, receipt, unified_diff)
project_cli(source_text) -> (projected, receipt, unified_diff)
```

`project_build` locates the unique, explicitly closed `bld_kernel_l2` function
and validates the three complete `bld_machine_module_from` calls, including
their order, argument lists, export-list names and counts, and error guards.
It changes only their three route bytes from `1` to `0`. A missing, additional,
reordered, already changed, or otherwise different call is refused. Calls in
other functions and text inside comments or strings are untouched.

`project_cli` requires the unique comparison
`c.strcmp(args[1], "build-runtime") = 0` inside `tool_main`. Only that literal
becomes `"seed-runtime"`. This is the temporary tool's explicit initial-runtime
command, not a fallback that consumes `--graph`. Every other source byte,
including usage text and other command branches, remains unchanged. Use this
temporary tool only for `seed-runtime`, not for `bootstrap` or an ordinary
generation build.

Both receipts have status `RECOVERY_P0_RUNTIME_RECIPE`, SHA-256 of the complete
input and result, UTF-8 byte positions of every edit, and the complete unified
diff. Reverse reconstruction verifies that no other byte changed. The CLI also
requires distinct source, projected output, receipt, and patch paths.

```sh
python dev/linux_bootstrap/seed_recovery/seed_runtime_recipe.py build \
  selfbuild/tools/build.lm2 path/to/recovery/build.lm2
python dev/linux_bootstrap/seed_recovery/seed_runtime_recipe.py cli \
  selfbuild/tools/lmxtool_methods.lm2 path/to/recovery/lmxtool_methods.lm2
python dev/linux_bootstrap/seed_recovery/test_seed_runtime_recipe.py -v
```

The seven small Python checks passed against the current sources and bounded
fixtures: exactly three changed bytes in the build recipe, exactly one CLI
literal, preservation outside the selected ranges including UTF-8 text,
comments and strings, and refusal of changed exports/routes, repeated
projection, duplicate dispatch, missing calls and extra calls. These checks do
not compile or execute a compiler or runtime. Example projected inputs,
receipts and patches are under
`build/linux_seed_recovery/seed_runtime_recipe_01/`.

The resulting first runtime is only `R_seed`. The current standalone frontend
builds its sources, the normal frontend-object/link recipe creates the first
hosted frontend on it, and then the **original** runtime recipe must regenerate
all three modules through real `--graph` commands. The final runtime's driver
must contain those new outputs and pass the current clock, deadline and
schedule C-door witnesses. P0 and graph L1 text need not be identical: the
published graph-route witnesses already record legitimate differences in
temporary variables and expression printing.

The published staged transition is documented in
`steps/witnesses/frontend-host-20261109/notes.md`,
`steps/witnesses/graph-machine-20261109/notes.md`, and
`steps/witnesses/hosted-chain-20261109/notes.md`. The last document removes the
historical transition mode from ordinary runtime builds. This recovery helper
does not restore that mode in canonical sources.
