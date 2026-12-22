# The first run on Windows (coder, 22 December 2026, 16:15–16:19, under four of the ten minutes; Opus's GO)

The C of the kernel accepted as j94 (`7389201d87ce`, `/tmp/k3-coder-fast-j94/generations/b/3/lmx.c`, read only), compiled in
WSL by the pinned TinyCC's `x86_64-win32` cross compiler with its own `libtcc1`, run on Windows 11 from a folder under the
scratchpad. Nothing was installed, nothing built in `build/`. No kernel file is changed by this page.

## Verdict

**As it is, the tool does not start on Windows**, and the two cases do not link. With two patches of mine in scratch copies
of the C (probes, not fixes) the tool translates a source and both cases pass. So «one text, one behaviour» is not yet so.

| what | as it is | with the probe patches |
| --- | --- | --- |
| `lmx.exe` translates the `callback` case | exit 70, not a word | exit 0, 15 s |
| its C against the Linux tool's | — | 7 lines of 945 KB differ (below); `lmx.lmx` byte for byte |
| `callback` case (C of the Linux tool) | does not link | exit 0, `kernel callback: PASS` |
| `executor_mail` case (C of the Linux tool) | does not link | exit 0, `… settings, typed exit, output bytes and receipt PASS` |

## What fails, by name

1. **The start gives up: `long double`.** `Message\chunk_size\open` answers 0 and the start returns silently (70). A type
   of 8 bytes is asked to hold 10: `Types\…\held` says 10 significant bytes where `LDBL_MANT_DIG` is 64. TinyCC's
   `include/float.h` chooses that macro **by the processor, not by the system**: on win32 it says 64 while
   `sizeof(long double)` is 8. (The archive's record of 0.9.28rc stopped at the same `bytes=8 held=10`.)
   The rule that would hold on both: a value's significant bytes are never more than `sizeof` — the probe patch added
   `bytes < 10` to that condition.
2. **The cases do not link: `GetTickCount64`** is not in TinyCC's `kernel32.def`. The tool does not reach it, so its link
   was clean; the clock of the cases does. (By the sources before 21cfabcd5 also `Fls*`; gone with it.) The probe used a
   one-name `.def`, which by your rule is no way to fix it: the clock needs another call under `win:` (which calls the
   list holds is not checked).
3. **The Windows tool writes different `long double` literals.** Six `long double … = 0.0` without `L`, and
   `positive >= 1.8446744073709552e+019L` where Linux writes `18446744073709551616.0L`. The second is another number where
   `long double` has 64 bits of mantissa: **C written on Windows would be wrong on Linux.** The printer of literals
   decides by the host's `long double`.
4. **Not a Windows matter, found by its compiler:** `Operations\list_to_int\take` is declared `int` and returns the
   pointer `list->last`; its caller takes it back as `void *` (C lines 13317, 20647: «cast between pointer and integer of
   different size»). On any 64-bit platform the upper half is lost; Linux works while the arena stands low. The Linux
   compiler said nothing.

## Point 3 after fable_pc's word (same day)

- The numeral does not reach the emitter from a declaration: the value is already converted by the translating machine and
  the record's name is the local's (`e :ldouble 0.1f` comes out as `0.100000001490116119385L`, `g :float 16777217.0` as
  `16777216.0f`, `h :ldouble 0x1.8p+2` as `6.0L`). fable_pc's shape: the reception into a typed place does not replace
  the numeral's record; that is the Builder's, to be given out by Opus. The emitter's part comes after it.
- A bare numeral in an expression takes the width of its neighbour, as it must: beside `ldouble` `0.1L`, beside `float`
  `0.1f`.
- Owed to the Writer's line: `toLmx` prints a computed floating value through the host's `printf` (msvcrt's exponent has
  three digits), so a saved graph would differ by platform.

## The second run (17:09–17:11), from `seed/linux/lmx.c` of d01827c1a (`abf5d2d9c778`), no probe patch

| what | result |
| --- | --- |
| `lmx.exe` | links with no warning, starts, translates the `callback` case: exit 0, 12 s; `lmx.lmx` byte for byte the Linux tool's |
| its C | the 7 known lines differ, nothing else (the printer that removes them, 775dfcb81, is not in this seed) |
| `executor_mail` case | exit 0, `… settings, typed exit, output bytes and receipt PASS` |
| `callback` case | **does not compile**: `LARGE_INTEGER moment = 0;` (and `rate`), a union zeroed by `0` |

The `callback` fault is mine (fix 2) and shows a fault of the writer: `moment :c.LARGE_INTEGER sys.c\zero(c.LARGE_INTEGER)`,
the prefix form, is printed `= 0` where a union or a struct needs `{0}`; on Linux that branch is not compiled, so neither
the generations nor the acceptance saw it. A probe copy with `= {0}` in those two lines (not a fix) compiles and runs:
`kernel callback: PASS`.

## The third run (18:43–18:44), from `seed/linux/lmx.c` of ce32a6b18 (`902ad04dabe7`), no patch

| what | result |
| --- | --- |
| `lmx.exe` | links with no warning; translates `callback`: exit 0, 13 s |
| its C | **byte for byte the Linux tool's** (and `lmx.lmx` too): the seven long double lines are gone, 2^64 is `18446744073709551616.0L` |
| `executor_mail` case | exit 0, PASS |
| `callback` case | does not compile, the same `= 0` of the zeroed union: the mend (my folder, ccc303c64) is not in this seed |

## Item 6 of the plan: what differs on Windows (18:44–18:48, the sources and seed of ce32a6b18)

| what | cases | result |
| --- | --- | --- |
| the end of the executor | `executor_mail`; `executor`, `executor_close_deferred` (probe `{0}`) | exit 0, PASS |
| the watchdog | `watchdog_deferred`; `watchdog_past` | exit 0; aborts as it must (exit 3 is `abort` there) |
| the clocks | `deadline_expiry`; `running` (probe `{0}`) | aborts as it must; exit 0, PASS |
| threads and their mail | `thread`, `thread_leave`, `running_message`; `callback` (probe `{0}`) | exit 0 |
| the listing of folders | no case of its own | proven by the tool: it lists every component folder of a recipe, and `lmx.exe` gave the Linux tool's C byte for byte |

"probe `{0}`": the zeroed union `LARGE_INTEGER x = 0;` of this seed replaced by `= {0}` in a copy of the C, not a fix (the
mend is in my folder, ccc303c64). `tests/platform_file.lm2`, which is no case of the acceptance, the tool does not
translate even on Linux (`name_type arena`): not a Windows matter. No program linked with a missing function or a warning,
and none needed `-pthread` or `atomic` there.

## The last line of item 6 (19:09, the seed of f5a8f3aca, `9f8184013d27`, no patch)

`executor`, `executor_close_deferred`, `running`, `callback`: they link and pass on Windows (exit 0). With the runs above, every
case of item 6 passes there on C that was written on Linux, and `lmx.exe` writes the same C back.
