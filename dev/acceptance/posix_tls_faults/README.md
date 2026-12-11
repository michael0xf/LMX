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

The same header and linker options can be used later with a generated P2 C
artifact whose TLS runtime calls the same POSIX entry points. No generator or
driver changes are required. These commands have not been run on WSL from this
checkout; the POSIX execution belongs in Terra's agreed window.
