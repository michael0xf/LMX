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

**This Mac is an Apple silicon M1 (arm64).** So this is a new processor for the kernel and not only a new system: everything so far ran on
x86-64. Look at these first, each by a program of ten lines before the whole kernel:

- does TinyCC of today make arm64 programs for macOS that start at all (Mach-O, code signing), which commit, and does it hold
  thread-local storage or the pthread keys the kernel uses (`kernel/thread_tls.lm2`);
- functions with `...` take their arguments another way on Apple arm64 than on x86-64: a call without the right prototype is silent
  wrong code there (`printf`, `snprintf` of `kernel/platform.lm2`);
- the atomics (`kernel/atomic_doors.lm2`): where TinyCC finds `__atomic_*` on macOS; arm64 orders memory more weakly than x86-64, so a
  missing barrier that never showed may show in the mail and in the Threads: run those cases a hundred times;
- pages are 16 KiB and not 4 KiB; the end of a Thread's stack is asked of the system by another function than on Linux.

If arm64 is closed by TinyCC itself, say so with the smallest program that shows it, and try the x86-64 build under Rosetta: that at
least answers the questions of macOS apart from those of the processor.
