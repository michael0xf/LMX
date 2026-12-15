# POSIX TLS failure injection

`interpose.h` is a test-only GNU ld wrapper for generated C. It injects one
selected failure into the pthread TLS path and forwards every other `malloc`
and `free` call to the real allocator. `LMX_TLS_FAULT_MODE` selects `none`,
`key`, `allocation`, `attach`, or `release`.

The Python-bootstrap case combines the TLS registry
[`posix_tls_failure_tls.lm2`](../../../lmx-dev/bootstrap/tests/fixtures/posix_tls_failure_tls.lm2)
with the package
[`posix_tls_failure.lm2`](../../../lmx-dev/bootstrap/tests/fixtures/posix_tls_failure.lm2).
From the repository root, translate the pair (choose `lp64` on Linux). All generated
files stay under the disposable build directory:

```sh
mkdir -p build/lmx_dev/posix_tls_faults
python -B lmx-dev/bootstrap/bootstrap.py \
  lmx-dev/bootstrap/tests/fixtures/posix_tls_failure_tls.lm2 \
  lmx-dev/bootstrap/tests/fixtures/posix_tls_failure.lm2 \
  --entry 'probe\run' --data-model lp64 \
  -o build/lmx_dev/posix_tls_faults/generated.c
```

On POSIX, compile its generated C with:

```sh
gcc -std=c99 -Wall -Wextra -Werror=implicit-function-declaration \
  -DLMX_USE_PTHREAD_TLS=1 -include dev/acceptance/posix_tls_faults/interpose.h \
  build/lmx_dev/posix_tls_faults/generated.c \
  -o build/lmx_dev/posix_tls_faults/tls-faults -pthread \
  -Wl,--wrap=pthread_key_create -Wl,--wrap=pthread_getspecific \
  -Wl,--wrap=pthread_setspecific -Wl,--wrap=malloc -Wl,--wrap=free
```

Run the same executable once for each value of `LMX_TLS_FAULT_MODE`. Every
failure case must exit 70 and print its `LMX: POSIX TLS ... failed` message.
The `attach` report must show exactly one free of the TLS block. On `release`,
the failed detach exits before the runtime frees the still-attached block. The
report also compares ordinary allocation/free calls with their delegated
counts, so an injected failure cannot silently replace unrelated allocator
behavior.

```sh
for mode in none key allocation attach release; do
  LMX_TLS_FAULT_MODE="$mode" build/lmx_dev/posix_tls_faults/tls-faults
  printf 'exit=%s\n' "$?"
done
```

## P2 emitted-C case

`p2_harness.c` includes the C that the real `l1_unit` program writes through
`LMX_P2_TLS_PROBE_OUT`. It makes one call to `p2_tls_address_stable()` to
initialize the key and attach one TLS block, then calls `LMX_TLS_RELEASE()`.
It is intentionally single-threaded because the interposer counters are
process-global. No generator or acceptance-driver changes are involved.

From the repository root in the agreed Linux/WSL slot, generate the emitted
unit by running only the `l1_unit` case through the standard WSL acceptance
launcher. This selects the machine-pinned TinyCC from `c99.json` and writes the
emitted unit into the disposable build directory:

```sh
mkdir -p build/lmx_dev/posix_tls_faults
LMX_P2_TLS_PROBE_OUT="$PWD/build/lmx_dev/posix_tls_faults/p2-tls-function-pointer.c" \
  .venv/lmx-dev/bin/python -B dev/wsl_acceptance/opus/wsl_acceptance.py \
  build/lmx_dev/acceptance-source-config.json tinycc --case l1_unit --jobs 1 --run-jobs 1
```

Build the separate interposer executable with GCC and ASan/UBSan. GNU ld `--wrap`
is only the fault-injection control, not part of the pinned TinyCC acceptance
chain:

```sh
gcc -std=c99 -Wall -Wextra -Werror=implicit-function-declaration \
  -fsanitize=address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=all \
  -DLMX_USE_PTHREAD_TLS=1 -include dev/acceptance/posix_tls_faults/interpose.h \
  -Ibuild/lmx_dev/posix_tls_faults dev/acceptance/posix_tls_faults/p2_harness.c \
  -o build/lmx_dev/posix_tls_faults/p2-tls-faults -pthread \
  -Wl,--wrap=pthread_key_create -Wl,--wrap=pthread_getspecific \
  -Wl,--wrap=pthread_setspecific -Wl,--wrap=malloc -Wl,--wrap=free
```

The checker runs each mode in a fresh process, with a 30-second timeout. It
checks the exit status, exactly one P2 failure diagnostic, and the target
TLS-block free count. For the injected `release` refusal only, it sets
`ASAN_OPTIONS=detect_leaks=0`: that path intentionally exits while the block is
still attached. The other modes retain the caller's ASan options (normally the
default leak detection setting).

The report checker itself has compile-free mock-output tests:

```sh
.venv/lmx-dev/bin/python -B dev/acceptance/posix_tls_faults/test_check_p2.py
```

```sh
.venv/lmx-dev/bin/python -B dev/acceptance/posix_tls_faults/check_p2.py \
  build/lmx_dev/posix_tls_faults/p2-tls-faults
```

Expected: `none` exits 0 and frees the attached block once; `key` and
`allocation` exit 70 without a TLS-block free; `attach` exits 70 after freeing
the just-allocated TLS block exactly once; `release` exits 70 without freeing
the still-attached block. Each injected failure prints one runtime diagnostic.
The script also verifies that all non-target malloc/free calls observed by the
interposer were delegated. Unlike the bootstrap fixture, this minimal P2
consumer may exercise no unrelated allocator calls, so it does not require a
positive count.

These POSIX commands have not been run on WSL from this checkout; execution
belongs in Terra's agreed window.
