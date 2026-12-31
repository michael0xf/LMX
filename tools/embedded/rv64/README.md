# Experimental Linux RISC-V 64 builds

Use a full checkout on Linux x86-64 with Bash, GCC, Python 3, GNU binutils,
curl, unzip, file, qemu-user and binutils-riscv64-linux-gnu. From the project
root run either command. Each output directory must be new.

```sh
bash tools/embedded/rv64/build.sh /tmp/rv-sdk
bash tools/embedded/rv64/terminal.sh /tmp/rv-terminal
```

- `/tmp/rv-sdk/LMX-Embedded` includes the shared musl library, C examples,
  adapter sources and the `compact/lmx` client. Build clients against
  musl. Both `compact/lmx` and `check` use the same Compact shared library.
- `/tmp/rv-terminal/LMX` contains a standalone static Commander for a Linux
  terminal. Launch `./lmx_commander` there. Its first run under emulation can
  take several minutes. The `abi/` directory in both Terminal and Graphics
  contains the Compact library and adapters. See `graphics.md` for the GUI.

Both use RV64GC and LP64D. A private build tree selects the module target
`linux-riscv64-musl` without touching shared platform headers in the checkout.
The cross compiler uses Grok's RV64 settings from the port checks. Host tools
use GCC. Each script tests the assembled binaries under QEMU before placing
the output. The terminal test creates its profile outside the distribution.

The scripts fetch Zig 0.15.2 and verify the wheel's SHA-256. For the SDK
self-test, the build also verifies the Alpine musl package and extracts its
RISC-V loader to the temporary directory. For an offline build set `ZIG_RV`
to the absolute path of Zig 0.15.2, `MUSL_RV_APK` to the local
`musl-1.2.5-r14.apk` for Alpine 3.22 riscv64, and `QEMU_RV` if the emulator
is outside PATH. The emulator and downloaded packages stay out of the kits.
