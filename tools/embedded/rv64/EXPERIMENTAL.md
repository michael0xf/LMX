# LMX Compact · ABI 1 · Linux RV64GC

Use this SDK on Linux with the LP64D ABI and musl. The language core,
module loader and HTTPS client are in `liblmx.so`. Link a musl host to this
library. The `check` and `compact/lmx` clients load the same library using
paths relative to their executables. Keep the extracted directory intact.

```sh
export LMX_APP_DIR="$HOME/.lmx"
mkdir -p "$LMX_APP_DIR"
./check
./compact/lmx check
./compact/lmx about
./compact/lmx install list
./compact/lmx --help
```

The catalogue target is `linux-riscv64-musl`. Module operations stay offline
unless you specify `--online --yes`. Add and remove print a plan until you
specify `--yes`.

See `ABI.md` for the headers and language adapters. To test a C host, run

```sh
cc -std=c99 example.c -L. '-Wl,-rpath,$ORIGIN' -llmx -o example
./example
```

The expected output is `count: 1`. The build runs the C examples, SDK
self-test and console client under QEMU. Packaging checks the adapter
declarations. Other host runtimes and physical hardware remain untested.
