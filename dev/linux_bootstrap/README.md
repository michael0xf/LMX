# Linux native bootstrap

This directory delivers Linux portability changes, initial-host recovery tools
and prepared C-kit build/check tools. It does **not** contain a completed
current native frontend, a verified normal hosted bundle, or a generated
production C kit. The author requested the source patch and observations
before a complete self-build; the long recovery run was interrupted and its
partial evidence was retained.

The [Russian observations report](astra/OBSERVATIONS.ru.md) records the actual
changes, reproduced pointer defect, component results and remaining boundaries.
Its selected receipts and logs are included in [astra/evidence](astra/evidence/).

This work starts from the maintained package at revision
`1d4c9cc8a4f712518b71f9d915d9444f569a93ee` and adds a Linux platform path.
The initial target is **Linux/x86_64 with GCC and Python 3.10 or newer**.
The compiler bundle keeps the project's `.exe` filenames; Linux executables
use native ELF. Those names do not imply Wine or a Windows binary.

There are two different operations here:

* The prepared **C seed kit builder** compiles shipped C and generated headers
  into the tool, hosted frontend, backend, libc and runtime objects. A complete
  generated production payload in the kit format is still absent. Since 4 Dec 2026
  the repository tracks the generated C and headers of the accepted Windows stage
  in [`seed/`](../../seed/README.md) (manifest with SHA-256; gcc recipe in
  `tools/build_from_seed.sh`); it is the candidate payload, untested on Linux.
  The intended new-host path
  needs no previous LMX executable or Git history. See [kit/SPEC.md](kit/SPEC.md).
* **Seed recovery** reconstructs missing generated imports from maintained
  sources and an explicitly pinned historical source producer. It establishes
  the initial provenance; it is not intended to remain a dependency of ordinary
  builds on a new machine. See [seed_recovery/RECOVERY.md](seed_recovery/RECOVERY.md).

## Observed checkpoint and limits

The current recovery attempt is `build/linux_bootstrap_stage_01/plain05`.
The outer execution was stopped with exit code **130** at the author's request.
Nineteen of the twenty-one modules in its frontend translation phase completed.
The core module completed checking all **515** methods; emission completed
indices 0 through **70** and reached `emit.method.begin` for index **71** before the
interruption. The emitter module had not started. This is partial translation,
not a successfully linked current standalone frontend.

The nested plain05/core receipts still say `RUNNING`: their final receipt writes
were not observed after external interruption. Preserve those original files and use a
separate interruption record for the observed exit and last trace. Do not
rewrite incomplete receipts as success or manufacture a normal terminal state.

| Check or deliverable | Actual scope and state |
| --- | --- |
| Historical source producer and bounded recovery projections | Individual retained translation/C/execution witnesses passed; they do not establish complete current-frontend acceptance. |
| Compiler selection, PATH handling and executable copying | Eighteen checks passed using actual generated recovery-tool functions. |
| Two current lower `flat` presence predicates | A native differential witness reproduced pointer-to-int truncation at a real allocated address and verified `flat != 0`; full current-frontend integration was not completed. |
| Source-only staging | Fourteen mechanics checks passed on all 1,937 current package files, without invoking a compiler, frontend or adapter. |
| G2 graph-provenance validation in the kit assembler | Twenty-eight focused guards passed on synthetic records; this is validator evidence, not a generated G2 or runtime result. |
| Current standalone frontend and its link | NOT_COMPLETED. |
| Normal hosted frontend/runtime, G1/G2 and fixedpoint | NOT_RUN. |
| Actual generated Linux runtime contract | NOT_RUN; its prepared harness and its own bounded helper checks are separate. |
| Production C kit, relocation/reproducibility builds and shipped native smoke | NOT_RUN; no usable generated production manifest is supplied. |

Existing tests remain in the source package. This Linux work has not established
that every test matches the current grammar/runtime or that the full suite
passes. Report future failures with their actual producer and inputs. A complete
G1/G2 run and the full test suite are separate choices under
[to_fable2_fast_build.md](../../to_fable2_fast_build.md); neither is a prerequisite
for delivering this source patch and the observations requested by the author.

## Platform configuration

The maintained recipe selects one compiler executable using `LM_CC`, then
`CC`, then the platform default. Linux uses `gcc` from `PATH`. A bare command
name is resolved before a child changes its working directory. An explicit
compiler that cannot be found causes a failure; it is not silently replaced.
An executable path may contain spaces. A value such as `CC='gcc -O2'` is not
a compiler executable and is refused; recipe arguments carry compiler flags.

The Linux C commands define `_POSIX_C_SOURCE=200809L` and `_DEFAULT_SOURCE`
and use `-pthread` during compilation and linking. The existing strict C99
diagnostics remain enabled. GCC is the tested driver; accepting a `CC` setting
does not by itself certify another compiler or another architecture.

Executable bundle copies preserve executable permission. Data copies remain
ordinary byte copies. Fixedpoint comparison compares ELF images as complete
byte sequences; the existing PE-specific masking applies only to a validated
PE image.

`selfbuild/src/l2src/lmx_platform.lm2` supplies the native clock and deadline
operations. The public clock and deadline modules continue to use the graph
route in the ordinary runtime recipe. POSIX time reads and deadline waits use
the same monotonic clock. The watchdog remembers its wake signal under its
mutex and is joined before its synchronization objects and storage are freed.
Worker handles keep `pthread_t` in their owned POSIX records. The pthread
trampolines have the actual pointer-result callback ABI.

## Reconstructing an initial source stage

The following recovery commands are run in the repository. Use new output
directories for each attempt. The historical revision must already be present
in Git; the script never downloads an unpinned seed executable.

```sh
python3 dev/linux_bootstrap/seed_recovery/probe_historical_machine_seed.py \
  722b30dce0a9c71027494dffa232bb2bbf60c8a8 \
  --normalize-pointer-truth --out build/linux-initial-seed

python3 dev/linux_bootstrap/seed_recovery/prepare_scalar_seed.py \
  --base build/linux-initial-seed --out build/linux-recovery-seed --build

python3 dev/linux_bootstrap/astra/build_recovery_tool.py \
  --seed build/linux-initial-seed \
  --producer build/linux-recovery-seed/l2trans-recovery-scalars-O2 \
  --out build/linux-recovery-tool --bootstrap-driver --seed-runtime

python3 dev/linux_bootstrap/astra/prepare_stage.py \
  --out build/linux-recovery-stage \
  --producer build/linux-recovery-seed/l2trans-recovery-scalars-O2 \
  --backend build/linux-initial-seed/l1trans
```

`prepare_stage.py` verifies every file against both maintained input manifests
before it creates the stage. It copies only the listed source package and
installs the explicit historical producer adapter and its L1 companion. It
does not prefill missing generated bodies or headers from another tree.

Invoke the recovery driver from the stage's separate `work` directory, with
absolute paths for its arguments. Its initial command is:

```text
RECOVERY_TOOL build-frontend REPO STAGE REPO/selfbuild STAGE/producer/l2trans.exe plain
```

The adapter accepts the recipe's explicit machine-library protocol and the
four-declaration primitive-profile prefix needed by P0. It refuses program
and `--graph` requests. Its spelling and proven type projections are recorded
per translation; the canonical maintained source is not rewritten to the
historical dialect.

The recovery producer has one additional machine-local classifier branch for
the exact generated foreign name `c.LmxRecoveryUllong`. This lets the reviewed
90 `ullong` type positions use a typedef of precisely `unsigned long long`;
it adds no initializer or numeric conversion. The source patch, type-site
inventory and executable numeric-reader witness are documented in
[SCALAR_ALIASES.md](seed_recovery/SCALAR_ALIASES.md). This producer is only the
initial recovery bridge. The maintained frontend must regenerate the ordinary
components from their original, unprojected sources.

Six call arguments also need their existing dereference expression grouped for
the old parser. The projection adds only parentheses to preserve the current
argument boundary. The exact sites and actual native differential checks are
in [DEREFERENCE_ACTUALS.md](seed_recovery/DEREFERENCE_ACTUALS.md).

After the current standalone frontend is available, its ordinary
`--primitive-profile` output must match that prefix exactly. All subsequent
runtime steps use the full current profile. The recorded chain then builds
the initial P0 runtime with the explicitly named `seed-runtime` recovery
command, hosts the current frontend, and returns to the ordinary graph-route
runtime and tool recipes. There is no automatic P0 fallback in `build-runtime`.

## Optional future continuation

The commands below describe a future route, not the next required task or an
already observed result. Resume only when further building is separately
needed. The initial recovery stage, adapter inputs and receipts retain their
original identities; do not rewrite them after applying the reviewed canonical
predicate fix or updated input manifests.

A completed, explicitly verified standalone frontend is required before these
steps. For this attempt the planned names are `SINIT=R/build/linux_bootstrap_stage_01`,
`FP=SINIT/plain05/l2trans.exe`, `SHOST=R/build/linux_host_stage_01`,
`SGATE=R/build/linux_normal_gate_stage_01`, and
`E=R/build/linux_normal_gate_evidence_01`, where `R` is the absolute repository
root. `D` is the retained recovery driver
`R/build/linux_recovery_driver_08/lmxtool`. These are planned paths, not a claim
that FP or any later output exists. A retry must use new output paths.

Once FP exists, retain its matching backend and libc beside it. Run its ordinary
`--primitive-profile` in a new evidence directory and verify that its first
four declarations equal the retained recovery prefix using
`seed_recovery/primitive_profile.py verify`. Preserve the corrected maintained
`inputs.list` and `inputs.sha256` before making a new source-only stage:

```text
python3 R/dev/linux_bootstrap/astra/prepare_stage.py --source-only --out SHOST
```

This mode copies only verified listed sources and creates `work/` and
`source-inputs.json`, with both manifest hashes and every copied file hash.
It installs no producer, adapter, backend or recovery-log directory.
`--source-only` rejects either `--producer` or `--backend`; ordinary recovery
mode continues to require both. The current source-only staging witness is a
file/argument check, not proof that the following compilation succeeds.

With absolute argv, run from `SHOST/work`:

```text
D seed-runtime R SHOST R/selfbuild FP rseed01
D build-frontend-host R SHOST R/selfbuild FP SHOST/rseed01 fhost01
D build-self R SHOST R/selfbuild SHOST/fhost01/l2trans.exe SHOST/rseed01/driver.o tnormal01
```

The explicit initial `seed-runtime` hop uses P0; it does not count as a normal
graph-route runtime. `build-self` takes the runtime object file, whereas
`build-frontend-host` takes its directory. Let
`T=SHOST/tnormal01/lmxtool-tool.exe` and `F=SHOST/fhost01/l2trans.exe` after those
actual builds succeed. Their initial runtime is linked into their images.

If a complete chain/fixedpoint gate is subsequently required, use this ordinary
route from a separate working directory. SGATE must be new, without generated
prefill from an older stage:

```text
T 0 entry 0 -- verify R/selfbuild/inputs.sha256 R/selfbuild
T 0 entry 0 -- stage-copy R/selfbuild/inputs.sha256 R/selfbuild SGATE
T 0 entry 0 -- bootstrap quick R SGATE SHOST/fhost01 F linux01 SGATE/tests/smoke.tsv
```

One invocation builds both full generations, so extra manual normal
runtime/frontend/tool generations before it are unnecessary. G1 uses the
maintained graph route for clock, deadline and schedule; the actual versioned
G1 tool and frontend build G2. The nine-row small list includes those three
platform-dependent modules. This route has not been executed in this delivery.

Quick mode does not compare fixedpoint. Its optional completion gate uses the
G2 tool's existing `checks` command with fifteen tab-separated, absolute rows:
ten `same` comparisons for frontend L1/C/backend C/libc C/object, runtime
C/production/observed objects and tool L1/C; three `exe-same` comparisons for
frontend/backend/tool; and two cross-verifications of the generations'
`consumed-inputs.sha256` against the other generation's snapshot. ELF comparison
is exact. Cross-verification avoids depending on POSIX directory enumeration
order. Keep source verification before and after this gate separate.

## Optional production kit assembly

The expected future tuple location is
`R/build/linux_normal_gate_stage_01/linux01/g2`. Only after it actually exists
and has the required evidence may it be selected for assembly. Let `G2` denote
that directory and retain SGATE unchanged while planning and packaging:

```text
python3 R/dev/linux_bootstrap/kit/assemble.py plan --stage SGATE --frontend G2/frontend --runtime G2/runtime --tool G2/tool --license R/LICENSE --recipe SGATE/tools/build.lm2 --output E/kit-plan.json
```

A plan's success means `awaiting-acceptance`, not a successful build. Record
actual normal frontend and tool commands, then write the strict acceptance
schema in [kit/ASSEMBLY.md](kit/ASSEMBLY.md) with the exact plan hash, argv/cwd,
zero integer exit codes and retained stdout/stderr hashes. Pending or expected
results are not acceptance. The prepared frontend check translates the two
functions in `kit/check_inputs/smoke.lm2` using SGATE's exact conversion and
primitive tables; its own output directory must be outside SGATE. A fixedpoint
`checks` run can supply the tool-role observation only when its real result
and exact read-only list are retained.

```text
python3 R/dev/linux_bootstrap/kit/assemble.py assemble --plan E/kit-plan.json --acceptance E/tuple-acceptance.json --out R/build/linux_c_kit_01
```

Assembly neither compiles nor executes the tuple. A future reproducibility
claim requires actual builds in separate new locations, comparison of their
outputs, and the shipped native check with the original stage paths unavailable.
Those production checks are deferred in this delivery, not reported as passes.
The runtime contract and the full language suite have their own stated scopes.

## Evidence and delivery

The directory [runtime_contract](runtime_contract/README.md) contains the
native clock, watchdog and worker lifetime witness. It compiles the actual
generated bodies, checks ordinary completion, and tests fatal expiry in an
isolated child. Its result supplements the project's targeted C-door checks.

The release kit must freeze the generated C, its complete local header
closure, the relevant generated L1/API inputs, the MIT license, and the source
and command provenance. The prepared kit builder verifies its complete inventory
before invoking GCC. Its receipt records the selected compiler, exact command
arguments, environment, output hashes and failures. Actual production generation,
relocation and execution remain future work.

The kit's separate `check.py` verifies a completed builder receipt and all
rebuilt artifacts, translates its small LMX machine library with the rebuilt
frontend and backend, and compiles and executes an independent C consumer.
It checks eight input pairs and sixteen native calls. The check fixtures and
their exact primitive/conversion tables are covered by the same kit manifest.
See [check_inputs/README.md](kit/check_inputs/README.md) for its actual scope.

Before any future assembly, preserve the complete selected stage and its normal
records/logs. The automatic consumed snapshot omits the root
`src/l2_eternal_driver.lm1`, which assembly still requires. Keep the exact C/L1
and generated-header closure, source manifests, bundle/consumed hashes, command
logs, plan and actual acceptance together. Existing interrupted recovery evidence
belongs to its original attempt and must not be relabelled as a normal generation.

Once a native bundle is actually available, use the maintained tool's normal `verify`,
`stage-copy` and build commands described in
[selfbuild/README.md](../../selfbuild/README.md#normal-source-selection).
Historical seed recovery is no longer a dependency of that normal cycle.
