# Experimental Linux RISC-V 64 builds

Use a full checkout on Linux x86-64 with Bash, GCC, Python 3, GNU binutils,
curl, unzip, file, qemu-user and binutils-riscv64-linux-gnu. From the project
root run either command. Each output directory must be new.

```sh
bash tools/embedded/rv64/build.sh /tmp/rv-sdk
bash tools/embedded/rv64/terminal.sh /tmp/rv-terminal
```

- `/tmp/rv-sdk/LMX-Embedded` includes the shared musl library, C examples,
  binding sources and static loader at `compact/lmx`. Build clients against
  musl. The shared library requires that libc in the host process.
- `/tmp/rv-terminal/LMX` contains a standalone static Commander for a Linux
  terminal. Launch `./lmx_commander` there. Its first run under emulation can
  take several minutes.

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
