# Assembling the generated C kit

`assemble.py` packages the **normal hosted tuple after it exists and has been
checked**. It never translates language sources, compiles C, runs an LMX image,
downloads files, consults Git history, or invokes a seed recovery adapter.
No production tuple, successful LMX acceptance, or usable production manifest
is implied by the presence of these scripts.

There are two steps: inspect and freeze explicit inputs with `plan`, then copy
that unchanged plan with `assemble` after recording real acceptance commands.
`describe` prints the required input layout, the compiler recipe, and an
unfilled acceptance shape. It works before generated inputs exist.

## Inputs from the normal recipes

All input paths must be absolute; spaces remain part of one path. Input files,
directories and their parents must not be symlinks. The four directories are
explicit arguments, even when they are siblings in one stage.

| Argument | Required generated content | Existing producer |
| --- | --- | --- |
| `--stage` | `headers/`, `src/`, their reachable generated C headers and L1 declarations/bodies, plus the actual `src/l2src/convert.lm2` and `primitive.lm2` inputs | The selected stage and its ordinary declaration/module/header steps |
| `--frontend` | `backend.c`, `backend-source.lm1`, `l1trans.exe`, `l2_libc.c`, `l2_libc.o`, `l2trans.c`, `l2trans.lm1`, `l2trans.o`, `l2trans-host.exe`, `l2trans.exe`, `launch.txt` | `bld_frontend_objects` followed by `bld_frontend_link`, or their `bld_frontend_host` wrapper |
| `--runtime` | `driver.c`, `driver.o`, `driver-observe.o` | `bld_runtime` |
| `--tool` | `lmxtool.c`, `lmxtool.lm1`, `lmxtool.o`, `lmxtool-tool.exe` | `bld_self` with the selected normal `driver.o` |
| `--license` | The repository's `LICENSE` | An explicit original license file |
| `--recipe` | The actual `selfbuild/tools/build.lm2` used for this tuple | An explicit source provenance file |

The required normal records are:

- `FRONTEND/record.txt`, `FRONTEND/link-record.txt`, and `FRONTEND/headers/record.txt`;
- `RUNTIME/record.txt` and `RUNTIME/headers/record.txt`;
- `TOOL/record.txt`.

Every command in these records must have `kind 0 exit 0`, an executable hash,
and a retained log matching its recorded SHA-256. Incomplete or failed attempts
are refused. A plain frontend without the normal hosted link record is not an
acceptable frontend input. The assembler neither searches earlier labels nor
uses an existing repository header/object as a missing-input replacement.

## Freeze a plan

```sh
python3 /ABS/dev/linux_bootstrap/kit/assemble.py plan \
  --stage /ABS/STAGE \
  --frontend /ABS/STAGE/HOSTED \
  --runtime /ABS/STAGE/RUNTIME \
  --tool /ABS/STAGE/TOOL \
  --license /ABS/REPO/LICENSE \
  --recipe /ABS/REPO/selfbuild/tools/build.lm2 \
  --output /ABS/SEPARATE/kit-plan.json
```

The plan path must be new and outside the generation roots. On success it
contains `status: awaiting-acceptance`; it is not a build result. Missing
generated inputs are a refusal, not permission to synthesize placeholder C.

The plan checks five actual C-to-L1 producer pairs:

| Generated C unit | Recorded L1 input |
| --- | --- |
| `FRONTEND/backend.c` | `FRONTEND/backend-source.lm1` |
| `FRONTEND/l2_libc.c` | `STAGE/src/l2src/l2_libc.lm1` |
| `RUNTIME/driver.c` | `STAGE/src/l2_eternal_driver.lm1` |
| `FRONTEND/l2trans.c` | `FRONTEND/l2trans.lm1` |
| `TOOL/lmxtool.c` | `TOOL/lmxtool.lm1` |

It verifies the corresponding compilation/link outputs and their ELF kind.
The normal runtime's `lmx_clock`, `lmx_process_deadline` and `lmx_schedule`
translations must retain their recorded hosted `--graph --library` route.
An unchanged G2 graph body may be recorded as `in` only when the assembler
also verifies the complete expected hosted graph command, its ordered exports,
and the current raw source, table and result hashes.
The hosted image and its promoted `l2trans.exe` must be byte-identical, and
`launch.txt` must contain exactly `0 entry 0 --` plus a newline.

There is a deliberate libc check. `bld_program_k` links `l2_libc.o` beside the
frontend passed to that recipe. During `bld_frontend_link` this can be the
**previous** bundle's libc, even though the new bundle also has a libc object.
Both the hosted frontend and tool must have linked the exact selected runtime
object, and their recorded libc input hash must equal the libc being packaged.
Different libc pathnames are allowed only when their bytes agree. A mismatch
requires resolving and checking the actual tuple; it is not silently replaced.

The compiler commands must match the supported normal recipe, including the
optimization, warnings, POSIX flags, include root, hook renames and runtime
observation define. The existing records print unquoted command lines, so the
assembler compares the known complete argument suffix; it does not turn those
lines into argv by splitting spaces. The final kit manifest uses actual JSON
argv arrays and does not have that ambiguity.

## Dependency closure

Only the explicit stage's `headers` directory is a generated C include root.
The assembler follows literal quoted includes recursively, checks all branches
conservatively, and preserves their relative paths. A quoted include found
beside a C unit outside that header root is refused. Absolute paths, traversal,
computed includes, `include_next`, and non-generated local headers are refused.
Angle-bracket system includes are listed in the plan and remain host C
toolchain dependencies.

For every `headers/DIR/NAME.lm1.h`, the corresponding
`src/DIR/NAME.h.lm1` must exist and match a successful recorded header
translation. A header regenerated with identical bytes can occur in an `in`
row rather than an `out` row; the assembler checks that case too. The L1 root
units and all their literal `predef`/`import` dependencies are copied into
`l1/`, with stage-relative paths preserved. These retained L1 files explain
the generated C and ABI; the new host does not run an L1 translator to build
this kit. All selected generated input hashes must occur in the normal records.

The package includes source C, the closed header/L1 set, the license, the launch
sidecar, builder/assembler documentation, exact original normal records and
their content-addressed logs. It records existing object and executable hashes
as provenance but **does not copy those objects or executables** into the kit.
The named build recipe must equal the staged `tools/build.lm2` recorded as an
input of the normal tool build; its staged platform methods are retained too.

The package also includes a separate new-host check: `check.py`,
`check_inputs/smoke.lm2`, `check_inputs/smoke_main.c` and
`check_inputs/README.md`. These files are pinned alongside the generated
payload. The two profiles used by that check, `check_inputs/convert.lm2` and
`check_inputs/primitive.lm2`, are copied from the explicit stage's
`src/l2src/` directory. Their exact current hashes must appear in an **input
row of a successful normal build step**. A standalone hash note, an output
row, or a copy found elsewhere in the repository is insufficient. The plan's
`new_host_check.profiles` records the source hash, consuming record, step line,
producer hash and retained log. Recomputing the plan checks these facts again
before assembly.

These maintained L2 profiles are check inputs, not inputs to the nine C build
steps. Neither assembling the package nor building it executes the check.

## Record actual acceptance

After checking the actual normal hosted frontend and normal tool, write a JSON
receipt with exactly the following top-level fields:

```json
{
  "format": "lmx-c-kit-acceptance-1",
  "status": "passed",
  "target": {"os": "linux", "arch": "x86_64"},
  "plan_sha256": "<SHA-256 of the exact completed plan file>",
  "checks": [
    {
      "name": "<unique actual check name>",
      "role": "frontend",
      "argv": ["<absolute selected l2trans.exe>", "0", "entry", "0", "--", "<actual arguments, one string each>"],
      "cwd": "<actual absolute working directory>",
      "exit_code": 0,
      "stdout": {"path": "<absolute retained stdout log>", "sha256": "<actual SHA-256>"},
      "stderr": {"path": "<absolute retained stderr log>", "sha256": "<actual SHA-256>"}
    }
  ]
}
```

This example is a schema illustration, not a completed receipt. At least one
real command for each role, `frontend` and `tool`, is required. Each command
must name the selected executable and its normal `0 entry 0 --` launch, have
exit code zero, and retain stdout/stderr logs whose hashes still match. An
additional P0, graph-input, runtime or generation acceptance result should be
reported with its actual coverage in the accompanying project report; this
assembler does not infer broad semantic correctness from a help command or
from successful C compilation.

The acceptance receipt is the maintainer's assertion about commands actually
run, with retained evidence. It is not a cryptographic signature and the
assembler does not rerun or independently prove those commands. Hashes protect
consistency with the stated evidence; they cannot authenticate a separately
replaced set of receipts.

## Assemble and use on a new host

```sh
python3 /ABS/dev/linux_bootstrap/kit/assemble.py assemble \
  --plan /ABS/SEPARATE/kit-plan.json \
  --acceptance /ABS/SEPARATE/tuple-acceptance.json \
  --out /ABS/SEPARATE/portable-c-kit

python3 /ABS/SEPARATE/portable-c-kit/build.py \
  --out /ANOTHER/EMPTY/PATH/seed

python3 /ABS/SEPARATE/portable-c-kit/check.py \
  --kit /ABS/SEPARATE/portable-c-kit \
  --bundle /ANOTHER/EMPTY/PATH/seed \
  --out /ANOTHER/NEW/PATH/check
```

Assembly recomputes the plan, repeats all origin/dependency checks and refuses
changed inputs. Its destination must be new or empty and separate from every
input directory/file. It copies files with mode `0644`, produces the exact
`lmx-c-kit-1` manifest, and validates it with the shipped builder without
invoking a compiler. Its result says `assembled`, with `compiled_or_run: false`.

The kit has five C translation units and nine ordered compiler steps. The
backend's existing combined GCC command is split into compile and link steps.
The runtime C is compiled twice, retaining `LMX_OBSERVE_WALK=0` and `=1`. The
hosted frontend uses `-O2 -fno-strict-aliasing`; the tool uses `-O0`; both retain
the normal driver hook renames. The libc and runtime use
`-O2 -fstrict-aliasing`. POSIX compile/link flags remain explicit. The output is:

- `frontend/l1trans.exe`, `frontend/l2trans.exe`, `frontend/l2_libc.o`, and `frontend/launch.txt`;
- `runtime/driver.o` and `runtime/driver-observe.o`;
- `tool/lmxtool-tool.exe` and ordinary intermediate objects.

Names ending in `.exe` remain the existing bundle convention; these are native
Linux ELF files. The new host needs Python 3, native GCC and its ordinary
assembler/linker/libc development files. It does not need Git, recovery code,
the producing repository or any of the original executable inputs. The builder
records its own compiler/version/argv/output receipts as specified in
[SPEC.md](SPEC.md). Building or testing this final kit is a separate observed
result; assembly itself does not claim it.

The explicit `check.py` command checks the relocated package and the successful
builder receipt before using the rebuilt hosted frontend and its rebuilt L1
backend. Its small machine-library fixture is translated to L1, then to C, and
compiled with a C caller before execution. The fixture uses ordinary `int`
operations and a generated public header; it has no runtime/driver link or
foreign ABI dependencies of its own. The hosted frontend used to translate it
is still the real image linked with the packaged runtime. See
[check_inputs/README.md](check_inputs/README.md) for the exact checks, inputs
and receipt boundary. A successful check is evidence for this stated route;
it does not stand for a full language suite or a bootstrap fixed point.
