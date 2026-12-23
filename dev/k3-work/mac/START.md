# mac: the kernel on macOS

**Goal.** The one C text of the kernel, `seed/linux/lmx.c`, compiles on macOS with TinyCC, starts, translates `src/` and writes itself
byte for byte (`tools/build_from_seed.sh`), and the acceptance passes there. The author: the C is «кроссплатформенный генерируемый
Си-отпечаток ядра»: ONE text for every platform, never a second one for macOS.

1. TinyCC for this Mac (Intel or Apple silicon: say which): the source and commit it was built from, its switches. Put nothing into the
   system without the user's word: build it under your home folder.
2. Compile `seed/linux/lmx.c` as it is. Write down every refusal: the function, the line, the cause. Known by reading:
   `pthread_getattr_np` (`kernel/platform.lm2`), libatomic, `-D_GNU_SOURCE`.
3. How Windows was done: `dev/k3-work/coder/WINDOWS-TARGET-DESIGN-20261222.md` and `WINDOWS-FIRST-RUN-20261222.md`; the platform branches
   (`os:`, `win:`) stand in `kernel/platform.lm2`, `memory.lm2`, `target.lm2`, `l1_platform.lm2`, `callback.lm2`. A page of half a sheet to
   `opus` BEFORE the code: which functions need a macOS branch and in what form that exists already. No new form of the language.
4. Then the change in your folder. A temporary patch of the C is allowed to learn what comes next; it is named as such and never shared
   as the result.
5. The proof: the self-build, `callback`, Threads, mail, clocks, then the whole table (`tools/lmx_dev/acceptance_cases.tsv`), its driver
   made to run on macOS in your folder.
