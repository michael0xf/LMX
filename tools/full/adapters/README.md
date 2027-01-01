# Run L2 adapters against Full

From an unpacked Linux or macOS kit, run this in the folder containing LMX.

```sh
bash LMX/abi/full/check/check.sh
```

The native library is for programs compiled from LMX via the L2 adapters.
The statically linked Commander launcher does not import the shared library
at startup. Use the adjacent `bindings/*.lm2` files as the source catalogue.
Some draft signatures still need implementation, type declarations or
selection of a platform-specific method. The sample shows the build steps.
When using Mbed TLS directly, pass `-I"$full/include"` and
`-DMBEDTLS_USER_CONFIG_FILE='"lmx_full_mbedtls.h"'` with `full` set to
the absolute path of this directory. The default Mbed TLS configuration
has a different ECDH context layout.

The kit needs Bash, a native C compiler named `cc` (or a path in `CC`)
and the system libraries required by the Full image. Keep the kit layout
intact. The example uses its own temporary directory and leaves the kit
untouched. It needs neither Python nor a checkout.

The script runs `LMX-Tool/lmx` on `src/program.lm2` with the three packages
under `src`. It checks that the translator registered all five methods in
`lm_program_rows`, links the generated C against the adjacent
`liblmx_full.so` or `liblmx_full.dylib`, then runs the client. The client
does not need a session of Commander. Its success message lists the five
adapters. A nonzero client exit identifies the failed check.

| Exit | L2 client check |
| --- | --- |
| 1 | SQLite runtime version agrees with the bundled header |
| 2 | LZ4 runtime version agrees with the bundled header |
| 3 | miniz accepts the DEFLATE archive `sample.zip` |
| 4 | Zstandard runtime version agrees with the bundled header |
| 5 | miniz rejects malformed ZIP input |
| 6 | cglm `glm_sign(-42)` gives `-1` |

The four library calls use actual shared exports. The cglm call uses
its header-inline body and needs no dynamic export. These checks exercise
five adapter bodies extracted from the source catalogue. The miniz DATA
uses the Tool's `c.` qualifier for its three native type aliases.

## Reproduce the report from a source checkout

From the repository root, substitute the paths to your build and kit.
The destination of `--sample` must be new or empty.

```sh
python3 -B tools/full/adapters/check.py \
    "$build/native/liblmx_full.so" "$build/adapters" \
    --tool "$kit/LMX-Tool/lmx" --sample "$kit/abi/full/check"
```

On macOS use `liblmx_full.dylib` and an objdump with Mach-O support.
For cross inspection, omit `--tool` and `--sample` and specify the target
`--nm` and `--objdump` as needed. Inspect the unstripped file to keep
private definitions visible. Compare the shipped image with `tools/full/audit.py`.

- `coverage.json` counts adapter entries by component and source evidence.
  A catalogue component can span several archives. Multiple entries can refer
  to the same name. The `unavailable` map records source candidates with
  unmet adapter requirements separately.
- `adapters.tsv` compares each catalogue `native_symbol` with the exact
  export and symbol tables. `defined_not_exported` includes private and
  static definitions. `not_observed` means neither table defined that name.
  `related_names` suggests possible spelling variants or compiler clones.
  A related name or ELF import provides no proof of a usable export.
- `review.tsv` lists unobserved names with no indexed implementation or
  at least one unguarded source body in the ordinary catalogue profile.
  Source paths, guards and profile labels are clues for investigation.
  They cannot establish which code the compiler emitted.
- `run.json` identifies the tested image and the five selected methods.
  Its status is `not_run` unless a native execution was requested.

An export match alone establishes neither the C signature nor L2 method
registration. Use the separate archive and linker map audit for retention
and a translated client for actual invocation.
