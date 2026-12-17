# The C of an entry for the Linux data model (S53L, 16 December)

Windows has no sanitizer, and its data model is llp64; the kernel is also built on Linux (lp64), where AddressSanitizer and UBSan exist. The C that the service writes depends on the target it is asked for, so for a run on WSL one translation is asked for that target:

1. Clean tree at the sha to be run (the gate checks it), the machine lock free (the gate waits for it), Haiku's GO.
2. `LMX_TARGET_MODEL=lp64 LMX_TARGET_OS=linux BATCH_TIMEOUT=3000 python -u batch_net_t.py WT PFX OUT.json 'reader_check=ReaderCheck\run'`: one lock capture, one analysis, jobs 1; the C of each entry is `<runDirectory>/<PFX>_<name>/output.c`, written in OUT.json (`s53l_gate.sh SHA` does it for reader_check: about 115 s, `passed`).
3. On WSL: `gcc -fsanitize=address,undefined -O1 -g output.c -o reader_check`, then run it with `LMX_KERNEL_TEST_ROOT` = the root of a clone of the same sha (reader_check prints that root as its first line; check it there). The first run of S53L (clone at 06ccc8a3, 16 December): exit 0, no finding, parser-set equal 526 wrong 0, stream 68/0, own 61/61. Step 3 is Haiku's; the exact line is in his receipt.

Files: `s53l_gate.sh` (the translation window, with its gate), `batch_net_t.py` (the batch translation with the target taken from the environment).
