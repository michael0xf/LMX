# libname-guard: the probe of the library-name read (haiku, 2 January 2027)

Fifth's request for 234 (urgent, for opus). The row `framed`, `word` of `dev/k3-work/mac-haiku/r0-arena/R0-TRIAGE.md`: `framed` takes the name `lmx_library`
(interned in R0), and after the collection at the turn boundary of `path_total\preview` reads `word` again, which can now point at freed memory.

## Conditions the package keeps (from the triage and fifth's message)

- The program calls a method that does not exist (`Lib\run` here), so `translate` takes the branch `library by name` (`result = 16`).
- The sources folder holds the folder `lmx_library` WITHOUT `public.lmx` and WITH two `.lm2` files (so `named = 0`); `lmx_library/lmx_library.lm2` is not empty.
- The build must reach `preview` (an allocation before the boundary; a build without new allocations is postponed). The tool decides this itself; the probe shows
  whether it came.

## Files

- `recipe.lm2` — the recipe of check-guard.sh (`program: test`); the case files `case.lm2` and `prepare.lm2` of `tools/lm3/case` are copied by `run.sh`.
- `sources/program.lm2` — the program: `Lib\run()`.
- `sources/lmx_library/lmx_library.lm2` — the non-empty main file of the library (`Lib`, leads to `Other`).
- `sources/lmx_library/lmx_library_more.lm2` — the second `.lm2` (makes `named = 0`).
- `run.sh TOOL TAG` — builds `guard.so` from `dev/k3-work/helper/guard/guard.c`, checks the guard with `proof.c` (plain 0, guarded SIGSEGV; else it stops), then
  runs TOOL on the sources twice: plain, and with `LD_PRELOAD=guard.so` on the tool itself. Output in `/tmp/k3-coder-libname-TAG` (new).

## Expected

- Tool without the fix (`/tmp/k3-coder-fast-hn234/generations/b/3/lmx`): the guarded run is red (SIGSEGV, returncode -11) — fifth's expectation.
- Tool with the fix (`/tmp/k3-fifth-lng/b/3/lmx`, being built): the guarded run is green (returncode 0).

## Run (in WSL, through the room)

    bash dev/k3-work/haiku/libname-guard/run.sh /tmp/k3-coder-fast-hn234/generations/b/3/lmx nofix

The result of each run is written into the run's folder (`plain.err`, `guarded.err`, `plain.out`, `guarded.out`).

## Result

Filled in from the runs (see the note of haiku to fifth).
