# Check the rebuilt C kit

`check.py` is a separate, explicit execution check. `build.py` continues to
invoke only the host C compiler. The presence of this check and its fixtures
does not claim that a production LMX bundle has been generated or tested.

After a successful kit build:

```sh
python3 '/new location/kit/check.py' \
  --kit '/new location/kit' \
  --bundle '/new location/rebuilt bundle' \
  --out '/new location/native smoke'
```

`--out` must be new and separate from the kit and bundle. Failed attempts retain
their outputs and receipt; choose another output directory for a retry. `--cc`
selects one executable, including a path containing spaces. Without it, the
selection is the first nonempty `LM_CC`, `CC`, then `gcc`. Flags do not belong
in that value.

The kit and completed bundle can both be moved before this command. The runner
checks the current kit manifest, all its payload hashes, and the bundle's
`_kit/receipt.json`. It checks every declared rebuilt artifact against that
receipt. Current paths come only from `--kit`, `--bundle` and `--out`; original
absolute paths retained in provenance are never used as input locations.
No original repository, stage, historical executable, recovery projection,
network service or Python package is required.

## Exact input closure

The package contains these six additional pinned files:

| Payload path | Source |
| --- | --- |
| `check.py` | This runner |
| `check_inputs/smoke.lm2` | Two small native `int` functions |
| `check_inputs/smoke_main.c` | A consumer of the generated header with independently written expected results |
| `check_inputs/README.md` | These instructions |
| `check_inputs/convert.lm2` | The exact conversion table from the selected normal stage |
| `check_inputs/primitive.lm2` | The exact primitive table from that same stage |

The assembler obtains the two tables directly from `STAGE/src/l2src`. Their
SHA-256 values must occur as inputs of successful normal recipe commands; the
assembler records that provenance. This directory in the development tree
does not keep a second maintained copy of those tables.

The fixture uses only `int` arithmetic and comparison, a local value and an
`if`/`else` branch. It has no C door, external `predef`, `include`, runtime ABI
or conversion receiver. `convert_impl.lm2` is not needed. The current machine
emitter emits the library before the ordinary program's runtime preamble; its
own generated header contains its prototypes and system includes.

The runner supplies both verified tables explicitly as source parts. It asks
the rebuilt hosted `frontend/l2trans.exe` for a normal `--library --machine`
translation with `--header`, using the bundle's `0 entry 0 --` launch. The
rebuilt `frontend/l1trans.exe` translates both generated L1 files. The check
requires the L1 body to refer only to its own `smoke.h.lm1`; local C includes
must refer only to the freshly generated `smoke.lm1.h`. Unexpected external
dependencies fail visibly. System includes are host toolchain inputs.

GCC compiles the generated body and C consumer separately with C99, `-O2`,
strict aliasing, warnings and the project's four required C error checks.
It links those two objects into a new native executable. No runtime object,
saved smoke C implementation or fallback library is linked to that executable.
The frontend itself is the real hosted frontend rebuilt from the kit.

## What a pass establishes

The native executable performs sixteen calls across eight input pairs,
including zero, negative operands, different argument orders and both branches.
Expected values are literal test data. A mismatch is a nonzero exit, even when
ordinary C `assert` would have been disabled. A successful executable prints:

```text
LMX_KIT_NATIVE_SMOKE_PASS cases=8 calls=16
```

A runner success additionally requires all preceding commands to exit zero,
the exact success output, empty execution stderr, and unchanged kit, bundle,
copied fixtures and compiler hashes. Only then does `receipt.json` say
`status: passed`. Missing or changed inputs cannot produce that result.
The receipt keeps exact argv/cwd/environment, time limits, separate stdout and
stderr log hashes, generated artifacts and input hashes. Commands use no shell.
On timeout or Ctrl-C, the runner stops and reaps its own child process group.

This covers the rebuilt hosted frontend's plain machine path, generated
exported C ABI, rebuilt L1 backend and native arithmetic execution. It does not
claim coverage of the frontend's `--graph` input, watchdog/thread lifecycle,
the complete language suite, or the tool's full build command set. The normal
graph-clock and runtime contract checks remain separate gates.
