# Experimental RISC-V 64 build

This SDK targets Linux RV64GC, LP64D and musl. Use a musl host application
with `liblmx.so`. The standalone Compact program in `compact/lmx` is static.
Both use the `linux-riscv64-musl` module catalogue target.

The build runs the C example, the SDK self-test and Compact under QEMU.
The binding sources are included for porting. Their ABI declarations are
checked during packaging. Other host runtimes and physical RISC-V hardware
remain untested. The examples below are shared across platforms.
