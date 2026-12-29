# KERNEL-STATUS on kernel 233 (mac-haiku, 30 December 2026)

The generator is `docs/spec/patterns/LMX_Fn_Receivers/tools/kernel_status.py` (the path `tools/kernel_status.py` does not exist).
It probes each catalogue path with the kernel Tool and with the LM3 runner, and writes the rows and, with `--page`, the Markdown page.

## Waiting for the released kernel
The page is made by the released kernel (mac-opus, 30 December 2026). The Tool `build/texts/mc/j1/lmx` has no commit and is not used for it
(it is 7a222fa51 with the 233M patch and the group_input edit). The LM3 runner is not built from the working tree (`LM3_TREE=1` is not used).

Needed when the release commit of 233 is named by opus:
1. Take the Tool from the release seed (its `seed/linux` build), and read its commit.
2. Build the LM3 runner from that commit: `sh tools/lm3/build.sh TOOL OUT` (the packages come from the commit written in `COMMIT` beside the Tool).
3. Run the generator through the window, one job:

    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 120 --mib 400 "mac-haiku: kernel status on 233" -- python3 -B docs/spec/patterns/LMX_Fn_Receivers/tools/kernel_status.py TOOL RUNNER --kernel 233 --date 2026-12-30 --tool-id "<commit> <sha256 of TOOL>" --runner-id "<commit> <sha256 of RUNNER>" --page build/mac-haiku/KERNEL-STATUS-233.md --jobs 1 --timeout 600

The page goes to `build/` (generated output). The committed `docs/spec/patterns/LMX_Fn_Receivers/KERNEL-STATUS.md` is not replaced here.
