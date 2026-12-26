# dyad: `select_add`, the bound of the non-Windows branch (mac-haiku, 26 December 2026)

## Finding
`third_party/lmx_c99_compact/vendor/dyad/src/dyad.c`, `select_add`, the branch that is not Windows:

    while (s->capacity * FD_SETSIZE < fd) {     # as vendored
    while (s->capacity * FD_SETSIZE <= fd) {    # the fix

`select_grow` gives each set `capacity * sizeof(fd_set)` bytes, that is `capacity * FD_SETSIZE` bits. A descriptor equal to
`capacity * FD_SETSIZE` (1024 at capacity 1) does not grow the set, and the bit is written past its end. The Windows branch
has its own bound and is not changed. `select_has` is guarded by `maxfd`, which `select_add` updates only after the bound.
(Finding 13 of `dev/k3-work/cloud-opus-3/FINDS.md`.)

## The mechanism (mac-opus chose it: option B)
The vendored folder stays as it came. One script of the systems package prepares the pinned source for every builder:

- `third_party/lmx_c99_compact/extensions/systems/prepare_dyad.sh SOURCE_DIR OUT_DIR`: checks the sha256 of the vendored
  `dyad.c` (pinned `e18636c8…`), applies the one patch `dyad-select-add.patch` to a copy, checks the result (pinned `dd3c9a49…`),
  and only then writes `OUT_DIR/dyad.c`. A different sum is refused with words and nothing is written.
- Called by: `extensions/systems/CMakeLists.txt` (the branch that is not Windows, at configure time, into the build folder);
  `docs/com.mtk.map/http/app/check/build.sh` (the one source row that names the vendored `dyad.c` is changed to the prepared
  copy in the build folder; any other naming is refused); the gcc line of `docs/com.mtk.map/http/app/README.md` (the script is
  called before it).
- `http.sources` says in its header that everything is byte for byte except `dyad/src/dyad.c`, and names the patch.
- Not covered: the Windows cross build (`dev/k3-work/haiku/http-win`, `build-http.sh` and `diag2-http.sh`) takes the vendored
  `dyad.c`; it is not changed here, as mac-opus asked.

## Checks (26 December 2026, Mac, Apple clang 17, macOS 25)
1. Script: the vendored file gives the prepared file with the pinned sum; a changed copy is refused with words, exit 2, and no
   output folder; no arguments give the usage.
2. Probe (`sh run.sh WORKDIR`; "after" is the file the script writes; test-only guard allocation and `free` off in the copies):
   the listening socket is 1024; before the fix `dyad_update` gives SIGBUS (138); after the fix it returns (0).
   Not usable here: AddressSanitizer (even a hello-world hangs at startup) and Guard Malloc (a one-byte overflow control exits 0).
3. CMake: a wrapper project that includes only the systems folder (stub `lmx_c99_target` and stub `LMX::mbedcrypto`/`LMX::zlib`,
   since LibSSH2 needs them) configures, and `cmake --build --target lmx_sys_dyad` compiles `dyad-prepared/dyad.c`; the vendored
   file is unchanged. The whole top-level project does not configure here (`extensions/scientific_hdf5` needs HDF5), which is not
   this change.
4. http check: `CC=clang sh docs/com.mtk.map/http/app/check/build.sh TOOL OUT` (see the result below).

## Not changed (observed)
- `1 << (fd % DYAD_UNSIGNED_BIT)` shifts a signed `int` (lines 241 and 263): undefined in C when the bit is 31; `1u` would be right.
- For descriptors above 1023, `select()` still receives `nfds` above `FD_SETSIZE`; the probe gave no error, but that limit is
  `select`'s own.

## Files in this folder
- `run.sh`, `probe/` — the reproduction (sources only; no binaries). The patch is not copied here: the one patch is
  `third_party/lmx_c99_compact/extensions/systems/dyad-select-add.patch`.
