# The width case, 32 and 33 names (helper)

The commands of `dev/k3-work/astra-1/machines/width.md`, section "Повтор", kept as one script, `run-width.sh`. Two changes: the 32-bit
product is a static build that runs natively (no qemu), and every result is a sha256 line, so the same script gives comparable results on
two machines. The script reads the repository and writes only under `OUT`.

    sh dev/k3-work/helper/width/run-width.sh G3 OUT        (from the repository root)

- `G3`: the generation-3 folder of the kernel (`lmx`, `lmx.c`, `lmx.lmx`, `lmx.build`), an absolute path.
- `OUT`: an empty folder for the results (not `build/`, not `build2/`).
- `M32FLAGS` (optional): extra `-m32` flags for the 32-bit headers and libraries; empty when `gcc-multilib` is installed system-wide.

Linux x86-64 runs every step. Where `gcc -m32` cannot link and run a static program (macOS), the script prints that it skipped the 32-bit steps,
and the 64-bit lines still come out. Results: `OUT/results.txt`. Compare the lines `names N, 64-bit tool: ... C sha256 ...` between machines.

## Kernel 221 (G3 = `/tmp/k3-coder-fast-j221/generations/b/3`, lmx sha256 `7773bdc891057b74...`)

| names | 64-bit tool: C sha256 | 32-bit tool: C sha256 | same |
| ---: | --- | --- | --- |
| 32 | `9aca31a806d38f86...` | `9aca31a806d38f86...` | yes |
| 33 | `da82f0172cc66e33...` | `e8c156454b430006...` | no |

- 33 names, 32-bit tool: the signature is `int * lm_n0, int * lm_n32`; the `lmx.lmx` text is the same as the 64-bit tool's.
- Two runtime messages of the 32-bit tool: `shift exponent 32 is too large for 32-bit type 'unsigned int'`, at `lmx.c` lines 79891:152 and
  75991:86 of the 32-bit product's C. `width.md` gives 80157:152 and 76253:86 for its own generation 3; the messages are the same.
- The generated C names no absolute path, so its sha256 does not depend on the machine.

## WSL here, without a system install

There is no root in this WSL, so the 32-bit headers and libraries come from a private prefix `P=/home/mtk/.local/opt/lmx-m32`: two packages
of the Ubuntu archive (jammy-updates), `lib32gcc-11-dev_11.4.0-1ubuntu1~22.04.5_amd64.deb` (2.3 MB) and
`libc6-dev-i386_2.35-0ubuntu3.20_amd64.deb` (1.4 MB), extracted with `dpkg -x`. Nothing was installed system-wide. The flags:

    M32FLAGS="-B$P/root/usr/lib/gcc/x86_64-linux-gnu/11/32/ -B$P/root/usr/lib32/ -L$P/root/usr/lib32 -I$P/root/usr/include -I$P/root/usr/include/x86_64-linux-gnu -I/usr/include/x86_64-linux-gnu"

A system install (`sudo apt install gcc-multilib`) needs no flags. The run that gave the table above went through the room queue (one build at a time).
