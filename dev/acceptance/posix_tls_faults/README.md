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
unit by running only the `l1_unit` case. Use the same pinned compiler/profile
arguments as the accepted short/full run; the environment variable is inherited
by that case's process:

```sh
mkdir -p build/lmx_dev/posix_tls_faults
export LMX_P2_TLS_PROBE_OUT="$PWD/build/lmx_dev/posix_tls_faults/p2-tls-function-pointer.c"
.venv/lmx-dev/bin/python -B lmx-dev/bootstrap/check_kernel_draft.py \
  --config build/lmx_dev/acceptance-source-config.json --case l1_unit \
  --no-sanitizers --timeout 900
unset LMX_P2_TLS_PROBE_OUT
```

Build a separate executable from that emitted source and the one-thread harness:

```sh
gcc -std=c99 -Wall -Wextra -Werror=implicit-function-declaration \
  -DLMX_USE_PTHREAD_TLS=1 -include dev/acceptance/posix_tls_faults/interpose.h \
  -Ibuild/lmx_dev/posix_tls_faults dev/acceptance/posix_tls_faults/p2_harness.c \
  -o build/lmx_dev/posix_tls_faults/p2-tls-faults -pthread \
  -Wl,--wrap=pthread_key_create -Wl,--wrap=pthread_getspecific \
  -Wl,--wrap=pthread_setspecific -Wl,--wrap=malloc -Wl,--wrap=free
```

Use the pinned compiler required by the current acceptance window in place of
`gcc` if that window requires it. The following command runs each mode in a
fresh process and checks the exit status, exactly one P2 failure diagnostic,
and the target TLS-block free count:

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
