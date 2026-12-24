# LibBF probe under TinyCC (haiku, 24 December 2026, for mac-numbers)

Source: `dev/k3-work/mac-numbers/bigint/libbf_probe.c` with `third_party/lmx_c99_compact/vendor/libbf/{libbf.c,cutils.c}`, `-I` of that
folder, `-D_GNU_SOURCE`, on Linux `-lm`; nothing changed in third_party (main at 66447ea80, extracted by git archive).

- Linux (WSL, the pinned TinyCC `lmx-tcc-jammy`): NOT BUILT. First error: `tcc: error: undefined symbol '__builtin_clzll'` (then
  `__builtin_clz`, `__builtin_ctz`): cutils.h uses GCC builtins that TinyCC does not provide (the same three on win32).
- With `shim.h` (this folder) included by `-include` (the three bit counts as functions; outside third_party):
  - Linux: built, run exit 0, 7 lines, SAME as libbf_probe.expected.
  - Windows (cross-built with the same shim by the pinned win32 TinyCC, run on Windows): 8 lines, SAME as the expected file after
    CRLF -> LF (the Windows text mode writes CRLF; the expected file has LF). The exit code was not read in that run.
