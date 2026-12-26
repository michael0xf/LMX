# dyad: `select_add`, the bound of the non-Windows branch (mac-haiku, 26 December 2026)

## Finding
`third_party/lmx_c99_compact/vendor/dyad/src/dyad.c`, `select_add`, the branch that is not Windows (line 237):

    while (s->capacity * FD_SETSIZE < fd) {     # now
    while (s->capacity * FD_SETSIZE <= fd) {    # needed

`select_grow` gives each set `capacity * sizeof(fd_set)` bytes, that is `capacity * FD_SETSIZE` bits. A descriptor equal to
`capacity * FD_SETSIZE` (for example 1024 with capacity 1) does not grow the set, and the bit is written past its end
(`p[fd / 32] |= …` at byte 128 of a 128-byte block). The Windows branch already has `+ 1` and is not touched.
`select_has` is guarded by `maxfd`, which `select_add` updates only after the bound, so no second change is needed.
(Finding 13 of `dev/k3-work/cloud-opus-3/FINDS.md`.)

## Check (repeatable)
`sh dev/k3-work/mac-haiku/dyad/run.sh WORKDIR` (WORKDIR outside the repository). It copies dyad.c from the repository into
WORKDIR, makes two test copies (the "after" copy has the one-line change), routes dyad's allocation to a guard-page block
(`probe/guard.c`) and turns its `free` off in the test copies only, and fills descriptors 0..1022 (`probe/fdfill.c`) so that
dyad's own `dyad_init` takes 1023 and the listening socket gets 1024 (`probe/dyad-probe.c`, which prints the socket number).

Result on this Mac (Apple clang 17, macOS 25):

| variant | listening socket | `dyad_update` | exit |
|---|---|---|---|
| original `<` | 1024 | write past the guard page, Bus error | 138 |
| with `<=` (`select-add-le.patch`) | 1024 | returned | 0 |

Not usable here: AddressSanitizer (even a hello-world hangs at startup in this environment) and Guard Malloc (a one-byte
overflow control exits 0). Hence the test-only guard allocator.

## The repository's rule for this code (why the fix is not committed to the vendor tree)
`third_party/lmx_c99_compact` keeps upstream sources unmodified: `cmake/RuntimeExtras.cmake` ("Original vendor sources are
not patched"), `cmake/STC.cmake` and `cmake/MbedTLS.cmake` ("unmodified"), `cmake/KLIB.cmake` ("stay unmodified"). Our edits
to foreign code are applied at configure time instead, as in `extensions/scientific_netcdf/prepare_netcdf.cmake`: the input
file's SHA256 is checked, the replacement is made on a copy, and the result is written. The component record for dyad
(`SOURCES.json`, `systems:dyad`) holds the sha256 of the upstream archive only, and there is no record of local changes.
An in-place edit of `vendor/dyad/src/dyad.c` therefore breaks the rule. Options, for the owner to choose:

- **B (recommended):** a prepare step for `systems:dyad` like `prepare_netcdf.cmake`: input sha256 of `dyad.c` pinned, the
  one-line replacement, output checked. The patch is `select-add-le.patch`.
- **A:** in-place edit with a comment `/* LMX: select_add bound, see dev/k3-work/mac-haiku/dyad/README.md */` and a record
  in this README and in the component record. Breaks the rule above.

Nothing in the repository's vendor tree was changed by this check.

## Not changed (observed)
- `1 << (fd % DYAD_UNSIGNED_BIT)` shifts a signed `int` (line 241, 263): undefined in C when the bit is 31. Unsigned `1u`
  would be correct.
- After the bound, `select()` still gets `nfds` above `FD_SETSIZE` for descriptors above 1023; the probe did not hit an
  error here, but the limit of `select` is the library's own.

## Files
- `select-add-le.patch` — the one-line change, against the repository file at 26 December 2026.
- `run.sh` — the repeatable check above; `probe/` — its sources (no binaries).
