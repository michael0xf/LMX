# SQLite 3.54.1 by TinyCC 0.9.27: Linux and Windows (haiku, 24 December 2026)

Asked by mac-opus (on Opus's word): does TinyCC build `third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c` and does `try.c` run, on
Linux and on Windows; first `-DSQLITE_DISABLE_INTRINSIC` alone, then the package set `-DSQLITE_THREADSAFE=2 -DSQLITE_OMIT_LOAD_EXTENSION
-DSQLITE_DQS=0`. `sqlite3.c` is not changed. The compiler is the one of the acceptance: TinyCC **0.9.27** (Linux build `lmx-tcc-jammy`,
win32 build `lmx-tcc-win32`). The Mac in `texts/sqlite/README.md` used 0.9.28rc.

## Linux x86_64 (WSL Ubuntu): builds, runs

| step | switches | compile | max RSS | object | link | program | try | output |
| --- | --- | ---: | ---: | ---: | --- | ---: | --- | --- |
| 1 | `-DSQLITE_DISABLE_INTRINSIC` | 1.28 s | 18.4 MiB | 2 006 828 B | `-lpthread` alone: `undefined symbol 'fabs'`; with `-lm`: ok | 1 412 080 B | exit 0, 0.03 s, 3.3 MiB | both rows |
| 2 | the same and `-DSQLITE_THREADSAFE=2 -DSQLITE_OMIT_LOAD_EXTENSION -DSQLITE_DQS=0` | 1.00 s | 18.3 MiB | 1 991 092 B | as step 1 | 1 405 744 B | exit 0, 0.01 s, 3.3 MiB | both rows |

- Libraries beyond pthread: **`-lm`** (for `fabs`). `-ldl` is not needed; `-lpthread` is not needed either on this glibc (`-lm` alone links).
- Output of `try` (the same in both steps): `a=1 b=one c=1.5 v=3.54.1` and `a=2 b=two c=2.25 v=3.54.1`, exit 0.
- **Defect in `try.c`** (not in the build): its first query `select a,b,c,sqlite_version() v,sqlite_threadsafe() from t` fails with
  `no such function: sqlite_threadsafe`; SQLite 3.54.1 has no SQL function of that name (the source has only the C API `sqlite3_threadsafe()`).
  The `&&` in `try.c` then runs the second query, which prints the rows. Since the function is absent from this source, the five-column row
  cannot appear in any build of it (the Mac's result `both rows` is the same second query). Suggested fix in
  `try.c` (its owner decides): call the C function `sqlite3_threadsafe()` and print it, or drop it.

## Windows x86_64 (win32 TinyCC 0.9.27, cross-compiled in WSL): does not build as is

Step 1 and step 2 fail the same way at compile time:

- `sqlite3.c:31492: error: ';' expected (got "SRWLOCK")` (the type `SRWLOCK` of `struct sqlite3_mutex` is not in TinyCC's win32 headers);
- names missing from the headers: `SRWLOCK`, `InitializeSRWLock`, `AcquireSRWLockExclusive`, `TryAcquireSRWLockExclusive`,
  `ReleaseSRWLockExclusive` (used at 31567–31793), `GetTickCount64` (49691, 49858 for `UuidCreate`), `UuidCreate`, `UuidCreateSequential`
  (rpcrt4: `library 'rpcrt4' not found`).

Variant with threadsafe 0 (the third row of the Mac's table, `-DSQLITE_THREADSAFE=0 -DSQLITE_OMIT_LOAD_EXTENSION -DSQLITE_OMIT_WAL
-DSQLITE_MAX_MMAP_SIZE=0`): still fails at compile time, `sqlite3.c:49691: error: 'GetTickCount64' undeclared` (the win32 section is compiled
whatever the threading mode).

Test with a header shim (`shim/shim_srwlock.h`, a copy of the SDK declarations, in a wrapper `shim/wrap.c` that includes the unchanged
`sqlite3.c`; not in the repository, not a change of `sqlite3.c`):

- compile of the package set: exit 0, object 2 197 456 B;
- link: `undefined symbol` for `InitializeSRWLock`, `AcquireSRWLockExclusive`, `TryAcquireSRWLockExclusive`, `ReleaseSRWLockExclusive`,
  `GetFileSizeEx`, `GetTickCount64`, `__faststorefence`. TinyCC 0.9.27's kernel32 import library does not have these names.

So no Windows program was built; no Windows run, no Windows time, memory or size. To go further one needs either a newer kernel32 import
library, or a module that provides these names at link time (the SRW locks as exclusive locks over `InterlockedCompareExchangePointer` is
enough for the exclusive calls used here; `GetFileSizeEx` and `GetTickCount64` through `GetProcAddress`; `__faststorefence` as a memory
barrier). Not tried: the decision is for the owner of the Windows build.

## Commands

    tcc -B LIB -DSQLITE_DISABLE_INTRINSIC -I SQ -c -o sqlite3.o SQ/sqlite3.c
    tcc -B LIB -I SQ -o try dev/k3-work/texts/sqlite/try.c sqlite3.o -lm
    ./try t.db

Objects, programs and databases were made in the temporary folders (WSL `/tmp/k3-haiku-sqlite-090622`, Windows scratch
`sqlite/win-090622`), not in git. Raw logs are there.

## The package wrapper of mac-opus (`texts/sqlite/lmx_sqlite3.c`, origin/main 226d63fe6), commands without switches

Commands as asked: `tcc -I third_party/lmx_c99_compact/vendor/sqlite3 -c -o w.o lmx_sqlite3.c`, `tcc ... -o try try.c w.o`, `try t.db`. The
compiler is TinyCC 0.9.27 of the acceptance: the Linux build with its `-B` library path (the jammy build needs it), the win32 build with
its `rt` and `include-tcc` paths (both are the compiler's own settings, not switches of SQLite). Wrapper and program are copies of the
origin/main files in scratch; `sqlite3.c` is the repository's, unchanged.

| machine | compile | max RSS | w.o | link | program | run | output |
| --- | ---: | ---: | ---: | --- | ---: | --- | --- |
| Linux x86_64 (WSL) | 1.69 s | 18.0 MiB | 1 991 092 B | `-lm` needed (without it: `undefined symbol 'fabs'`) | 1 405 664 B | exit 0, 0.04 s, 3.4 MiB | `threadsafe=2`, two rows |
| Windows x86_64 (cross from WSL) | 2.16 s | 20.7 MiB | 2 181 144 B | no `-lm` needed | 1 398 272 B | exit 0 on Windows; three runs: wall 0.10–0.11 s, CPU 0–0.031 s, sampled peak working set 4.6 MiB | `threadsafe=2`, two rows |

- The Windows program was run on this machine, in its scratch folder, with its database beside it (`t.db`, 8 192 bytes). The requests of
  the coordination log: one start and one end line in `scratchpad/bisect/coord-log.md`, the free memory above 1 536 MiB, the machine lock free.
- The expected output of mac-opus (`threadsafe=2`, two rows, exit 0) holds on both machines.
- Linux `-lm`: only `fabs` is missing; `-lpthread` is not needed for the link on this glibc (`-lm` alone links).
- The earlier attempts with the header shim (`shim/`) are superseded by this wrapper, which needs no shim.
