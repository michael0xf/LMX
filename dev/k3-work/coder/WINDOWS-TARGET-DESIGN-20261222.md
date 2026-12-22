# One C text for every platform (design, second shape; coder, 22 December 2026; for fable_pc, before any code)

This page replaces the first shape (a target chosen at translation). The author, 20 December: the generated C of the
kernel is «тупо тот же самый генерированный … Си который просто перенесли между платформами»
(`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md`); `html/introduction.en.md:27`: a snapshot «compiled on the
target system». So the text is one, and the C compiler of the machine picks the platform. TinyCC only; nothing is built
on Windows by steps 1 and 2.

## Step 1. `os:` is printed as branches of the preprocessor, every branch translated

- What stands under `os:` in the kernel today: the include items at a module's top (`platform.lm2`, `l1_platform.lm2`)
  and method groups (`platform.lm2` seven, `l1_platform.lm2` two, `target.lm2` one). In all of them `win:` and
  `default:` write the same names with the same signatures (checked).
- The C condition of a branch word is one fact of the C interface, a record in LMX beside the records of cdoor:
  `win` is `defined(_WIN32)`; `default` is what no other branch took.
- Includes: the `win:` items under `#if defined(_WIN32)`, the `default:` items under `#else`, then `#endif`.
- A method written in both branches is one C name: one prototype, and two whole definitions, one under `#if`, one under
  `#else`. The walk translates both bodies, each reading the cells of its own branch. A call gives the same C for either.
- Branches whose signatures differ, a name one branch lacks while it is called, or anything under `os:` that is neither an
  include item nor a method: not written yet (15). The general form, a call whose C differs by branch printed under the
  same `#if`, is the thing not written; no rule forbids such a source.
- A method under `os:` is two nodes of the graph (one per branch) and one C name. The graph is the same on every
  platform, and the native entry of the running platform answers for the node of its own branch.
- Approved by fable_pc (22 December) with two things to try in the code step: compare the old and the new `lmx.c` after
  the pinned TinyCC's preprocessor on Linux (`-E`, no line markers), and one look whether the pinned TinyCC's own sources
  give a `x86_64-win32` cross compiler that takes the `win` branch with `-c`.
- The look is taken (22 December, WSL): the pinned TinyCC builds `x86_64-win32-tcc` from the sources of its own version
  (Ubuntu's `orig.tar.bz2`, hash as in the `.dsc`); it is kept at `/home/mtk/.local/opt/lmx-tcc-win32` for `-c` checks.
  It takes `windows.h`, `direct.h`, `dirent.h`, the `__atomic_*` prototypes, `GetTickCount64`, `TlsAlloc`, defines
  `_WIN32`, and `long double` is 8 there. **TinyCC 0.9.27 has no `__thread`, native or cross** (that is why Linux builds
  with `LMX_USE_PTHREAD_TLS`), and `__declspec(thread)` passes silently while the archive's record saw one address for
  three threads. So the thread-local text the translator prints has no Windows form TinyCC compiles: it needs a `_WIN32`
  branch by `TlsAlloc`/`TlsGetValue` (`l1_receivers.lm2:253-290`), a step of its own before the whole `lmx.c` passes
  `-c`.
- With that step (fable_pc, 22 December; not in step 1, which keeps the C unchanged): the thread-local text has two
  forms, pthread keys and `TlsAlloc`, chosen by the platform's condition like every `os:` branch; the `#else` branch
  (`__thread`, `_MSC_VER`) serves no compiler the project uses and leaves — a text that compiles and is wrong is worse
  than one that is absent — and `-DLMX_USE_PTHREAD_TLS=1` leaves the row with it.
- What leaves: the choice at `unit.lm2:132`; the walk's `state\target` (which nothing sets: today a method body takes
  `default:` even under a `win` target); `Target\target\name` as a chooser.
- First to look at: `l1_platform.lm2:100-112` (`conditional\join`) already sets two texts under `#ifdef _WIN32`; no
  method of the kernel calls it today. Whether the printing stands on it is the first thing the code step settles.
- Changes with it: `docs/spec/L2_L3_CODING_INSTRUCTION.md:294-296`. New text: «`os:` with `win:` and `default:` branches
  ([L2 §20](L2_spec_en.md#lowlevel-abi)); every branch is translated, and the one C text holds each under its platform's
  preprocessor condition (`win:` under `#if defined(_WIN32)`, `default:` under `#else`). A name both branches write has
  one signature; where the signatures differ the translator does not write it yet.»
- Proof: generations equal; the Linux acceptance as before (the same behaviour); the C holds both branches
  (`GetCurrentThreadId` and `pthread_self`, `windows.h` under `#if`). The `win` text is compiled by nothing yet: an error
  in it stays hidden until the Windows check build, and this step does not claim otherwise. The seed is refreshed.

## Step 2. What only a command line can say: `lmx.build`

```lmx
    targets:
        default:
            switches: "-DLMX_USE_PTHREAD_TLS=1" "-DLMX_USE_LIBATOMIC=1" "-pthread"
            libraries: "atomic"
```

A row is named by the branch word. The tool writes **every** row into `lmx.build` beside `lmx.c`; `build_from_seed.sh`
and the five other scripts take their own row from the file and hold no switch. No row names a compiler or its version.
The two `-D` switches leave the row when the text itself carries them under the platform's branch. Proof: the C byte for
byte, the seed reproducing both files. No `seed/<target>/`.

## The thread-local places under Windows (a step of its own; after step 1, before step 3)

`l1_receivers.lm2` (`tls_unit_text`, `tls_runtime`) prints one of two forms chosen by `-DLMX_USE_PTHREAD_TLS`; the
second (`__thread`, `__declspec(thread)` for `_MSC_VER`) serves no compiler of the project. New shape, one text:

```c
#if defined(_WIN32)
/* LmThreadState; a slot made once; the block made at a thread's first use and freed at the thread's end */
static DWORD lm_tls_key; static volatile LONG lm_tls_once;          /* 0 none, 1 being made, 2 made */
static void WINAPI lm_tls_end(void *block) { free(block); }
/* lm_tls_state: InterlockedCompareExchange 0->1, FlsAlloc(lm_tls_end), 2; others wait by Sleep(0); FlsGetValue,
   malloc and FlsSetValue as the POSIX function does; LMX_TLS_RELEASE: FlsSetValue(0) and free */
#else
/* the pthread text of today, unchanged */
#endif
```

- `FlsAlloc`, not `TlsAlloc`: it takes a function called at the thread's end, as `pthread_key_create` takes `free`; a
  `TlsAlloc` slot has none and a thread that does not release would leak. The kernel makes no fibers, so per fiber is
  per thread. (`InitOnceExecuteOnce` is not declared by TinyCC's Windows headers; `FlsAlloc`,
  `InterlockedCompareExchange` are.)
- `__thread`, `_MSC_VER`, `LMX_THREAD_LOCAL` and the switch leave; the scripts stop passing it with `lmx.build`
  (step 2), and pass it harmlessly until then.
- Proof: with the switch, the old `lmx.c` and without it the new one are the same after `-E` on Linux; the cross
  compiler takes the whole `lmx.c` with `-c` and no `-D__thread=`; generations, acceptance.
- Not settled by this: at link on Windows the `__atomic_*` calls need their definitions (no libatomic there); that is
  for the check build.

## Step 3 and after

`<dirent.h>` (`platform.lm2:4`) and «an absolute path begins with `/`» (`l1_platform.lm2:65`) move into their `os:`
branches. Then the short Windows check build with the `callback` case (Opus's word for the machine first). No size stands
as a number in the text or in the imprint's commands where C's `sizeof` says it (`long double` is 8 bytes in the Windows
TinyCC of the archive's record, 16 here): to be checked before that build. `executor_watchdog` in a form TinyCC builds
(without `--wrap`) is a case of its own.
