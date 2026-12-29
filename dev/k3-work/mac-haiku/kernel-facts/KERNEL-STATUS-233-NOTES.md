# KERNEL-STATUS on kernel 233 (mac-haiku, 30 December 2026)

The generator is `docs/spec/patterns/LMX_Fn_Receivers/tools/kernel_status.py` (the path `tools/kernel_status.py` does not exist).
It probes each catalogue path with the kernel Tool and with the LM3 runner, and writes the rows and, with `--page`, the Markdown page.

## What it needs on this Mac
1. The kernel Tool: `build/texts/mc/j1/lmx` (built over 233M, per mac-opus). No `COMMIT` file stands beside it. Needed: the commit it was built from.
2. The LM3 runner, built by `tools/lm3/build.sh TOOL OUT`. That script takes the sources by `git archive` from the commit written in `COMMIT` beside the Tool. Without that file, `LM3_TREE=1 sh tools/lm3/build.sh TOOL OUT` builds from the working tree (not yet committed).
3. Identities for the page: `--tool-id "<commit> <sha256 of the Tool>"` and `--runner-id "<commit> <sha256 of the runner>"`.

## Command (after 1 and 2; through the window, one job)
    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 400 "mac-haiku: kernel status on 233" -- python3 -B docs/spec/patterns/LMX_Fn_Receivers/tools/kernel_status.py build/texts/mc/j1/lmx build/mac-haiku/lm3/lm3 --kernel 233 --date 2026-12-30 --tool-id "<commit> <sha256 of j1/lmx>" --runner-id "<commit> <sha256 of the runner>" --page build/mac-haiku/KERNEL-STATUS-233.md --jobs 1 --timeout 600

The page goes to `build/` (generated output). The committed `docs/spec/patterns/LMX_Fn_Receivers/KERNEL-STATUS.md` is not replaced here; whoever owns it decides whether the new page replaces it.

## Open
- The commit of `build/texts/mc/j1/lmx` (asked of mac-opus).
- The catalogue probe has no count in advance; `--jobs 1` keeps it inside the window's one place.
