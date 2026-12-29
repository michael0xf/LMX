# Trial build of the kernel for Android arm64 (haiku, 28 December 2026)

Opus's task (the author's question: how far is the Android build). The aim is facts, not a fix: what does not compile, what does not link,
does it run. The C file is not changed; no mend of the kernel is made here.

## Step 1. The NDK (done)

| Item | Value |
| --- | --- |
| Version | Android NDK **r30**, the page's «Latest LTS Version (r30)» (developer.android.com/ndk/downloads) |
| Archive | `android-ndk-r30-linux.zip`, Linux (x86_64), from `https://dl.google.com/android/repository/android-ndk-r30-linux.zip` |
| Size | 738 633 529 bytes (about 705 MiB) packed; 2.3 GB unpacked |
| SHA-1 | `5107f898313790e449e87eee2183d9a20602dee9`, the same as the page's table row (checked before unpacking) |
| Downloaded to | WSL `/home/mtk/.local/opt/android-ndk-dl/android-ndk-r30-linux.zip` |
| Unpacked to | WSL `/home/mtk/.local/opt/android-ndk` (the top folder of the zip renamed) |
| Compiler | `/home/mtk/.local/opt/android-ndk/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android21-clang` (clang 21.0.0, Android r574158c) |

Commands: `dev/k3-work/haiku/android/unpack-ndk.sh` (checks the SHA-1, then unpacks; run through `room_wsl_q.sh`).
Times: download 1 minute or less; unpack about 1 minute in the room (07:53:09 to 07:54:05).

## Step 1b. The emulator for the run (done, no root)

WSL has no passwordless `sudo`, so the package is taken without installing it:
`apt-get download qemu-user-static` (version `1:6.2+dfsg-2ubuntu6.32`, 13.1 MB), then `dpkg -x` into
`/home/mtk/.local/opt/qemu`. The binary `/home/mtk/.local/opt/qemu/usr/bin/qemu-aarch64-static` (5.6 MB) is static (`ldd`: not a dynamic
executable), so it needs no library of its own.

## Step 2. The C file and the two compiles (done)

`seed/linux/lmx.c` of origin/main (commit `2f05ec90b` last changed it; main at `e4958147e` at the last fetch). The copy in
`/tmp/k3-coder-haiku-android/lmx.c` has SHA-1 `710f530070fa2e795672c1756e51db3aad6ffb49` (179 019 lines), the same as the tracked file.

The switches are those of `seed/linux/lmx.build` for Linux (`-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror
-Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1`); the link adds `-lm` (and `-latomic`
is not needed by the NDK's bionic).

| Build | Result |
| --- | --- |
| arm64, `compile-android.sh` (`-O1 -c`) | exit 0 in 53 s; 0 error lines, 0 warning lines; `lmx.o` 3 673 976 bytes |
| arm64 link, `-static -lm` | exit 0; `lmx-android` 11 892 568 bytes; ELF64, AArch64, EXEC |
| x86_64 NDK, `build-x86_64.sh` (`x86_64-linux-android21-clang`, same switches) | compile exit 0 in 79 s, 0 errors, 0 warnings; link exit 0; `lmx-android-x86_64` 11 870 000 bytes |
| reference, gcc -O1 (`checks-and-ref.sh`) | exit 0 in 57 s; 0 errors, 0 warnings; 2 377 328 bytes |

## Step 3. The text beside each binary

A binary reads its text under its own name with the ending `.lmx`, in its own folder (the seed's `stub.lm2`, lines 228–265: the name with
the ending changed; «the program does not start» when the file is missing). The text of the seed is the file tracked beside its C:
`git cat-file blob origin/main:seed/linux/lmx.lmx`, 6 550 898 bytes, SHA-1 `f5ee321c36251275`, no CR bytes. The C's second line names it:
`/* text 6550898 666b3710d53a1478 726 9fb124f0218c4c9e */`. The copy placed beside `lmx-android`, `x86_64/lmx-android-x86_64` and
`ref-gcc/lmx` is that file under the name of the binary with `.lmx`.

Mistakes on the way, kept for the record: the text taken from the tool of 229 (6 450 370 bytes, another walk: its C says `8581be9c811dcc8c`)
gave a segfault (exit 139) on the x86 copy and a silence on the arm64 binary; a translation of the seed's sources by 229 gave a text of the same
other walk (40 s). Neither is used.

## Step 4. The first check: no arguments

| Binary | Result |
| --- | --- |
| gcc -O1 reference | exit 2 in 6 s; 106 bytes of usage: «tool: the start was given 1 launch values; the single start needs five, the list road takes three or four» |
| NDK x86_64, native | exit 2 in 4 s; the same 106 bytes |
| NDK arm64 under qemu-aarch64 | exit 124 after 600 s (the timeout of the check); no output at all |
| the same under qemu with `-strace`, 60 s, twice, 10 s apart | 132 system calls in 60 s in both runs: 40 mmap, 29 prctl (PR_SET_VMA, EFAULT: harmless, bionic only names its memory), 14 read, 11 mprotect, 5 madvise, 5 clock_gettime, 4 munmap; the mmap addresses and lengths are the same in both runs (262 144 to 274 432 bytes; the last one at 0x5714e59000): the sequence repeats, it does not grow |

So the start of the big tool under the emulator is slow in its own code, not a loop of growing allocations, and it does not finish the
first check in ten minutes. The small programs run at once (below).

## Step 5. Small programs on arm64 under qemu (done, 3 of 3)

Each is translated here by k3-tool (`/home/mtk/k3-tool/lmx`, its text beside it, acceptance with `LMX_KEEP=1`), its product C is compiled for
arm64 by the NDK (`-O1 -static -pthread -lm`, 0 errors and 0 warnings), its product text is put beside the binary, and it runs under
`qemu-aarch64-static` with a bound of 60 s (`small-arm64.sh`).

| Row | Kind | Translation (k3-tool, here) | arm64 under qemu | Expected |
| --- | --- | --- | --- | --- |
| return3_alone | no letter, no Array | PASS | exit 3 in 0 s | 3 |
| letter_graph | a small actor with a letter | PASS | exit 0 in 0 s | 0 |
| array_flat_six | an Array | PASS | exit 0 in 0 s | 0 |

So the translated C of a program runs on arm64 with bionic; the slowness is in the start of the big tool under the emulator.

## Step 6. The five rows of the big tool

Rows: `return3_alone block_sum_if root_call_control form_sum field_0` (`run-android-rows.sh` / `native-rows.sh`; acceptance with `LMX_KEEP=1`).

| Tool | Result |
| --- | --- |
| NDK x86_64 (`native-rows.sh`, tag `x86ndk`) | PASS on all five; the run took 710 s |
| gcc -O1 reference (tag `ref`) | PASS on all five; the run took 821 s |
| NDK arm64 under qemu, the five rows | not run: stopped by Opus's order until the start is explained |

Comparison of the products of the five rows (`compare-rows.sh x86ndk ref`, which compares the whole files, so it reports 0 of 5 the same):
the five C files have the same number of lines (137 358, 137 361, 137 365, 137 366, 137 379) and differ in one line only, line 2, the last
field of its header `/* text N hash N hash */`: `0000000000000000` in the NDK x86_64 build, `9fb124f0218c4c9e` in the gcc build (the value that
the seed's C carries in the same place). The rest of every file is the same byte for byte. That field is not a difference of the translated
program; what it names is the subject of the next question (the tool's own identity in the header) and is not decided here.

## Commands

    sh dev/k3-work/haiku/android/unpack-ndk.sh                 # step 1, in the WSL room
    sh dev/k3-work/haiku/android/compile-android.sh            # step 2, arm64, -O1 -c, in the room
    sh dev/k3-work/haiku/android/build-x86_64.sh               # step 2, x86_64 NDK: compile, link, start
    sh dev/k3-work/haiku/android/checks-and-ref.sh             # the seed text beside each binary, the gcc -O1 reference, the first check
    sh dev/k3-work/haiku/android/small-arm64.sh                # step 5: three small rows, k3-tool here, arm64 under qemu
    sh dev/k3-work/haiku/android/native-rows.sh                # step 6: the five rows on NDK x86_64 and on the gcc reference
    sh dev/k3-work/haiku/android/compare-rows.sh x86ndk ref    # the byte-for-byte comparison of the products
    sh dev/k3-work/haiku/android/strace-twice.sh               # step 4: the trace of the start under qemu, twice

Each command runs through `tools/lmx_dev/room_wsl.sh` (the WSL room), one heavy job at a time; the scripts are in this folder.
