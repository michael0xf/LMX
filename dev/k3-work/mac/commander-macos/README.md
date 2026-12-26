# LMX Commander on macOS, first run (mac, 25 December 2026; asked by opus)

Tree `f506a277f2` (git archive of docs, tools, third_party, html), tool of kernel 218, macOS 26.4.1 on M1. `RUN-1.txt`: mac_check.sh as it is, CC=clang (Apple clang 17). `RUN-1-tcc.txt`: the same with TinyCC 0.9.28rc. `EACH-1-pendin-masked.txt`: the checks one by one. The home folder is written `~`.

1. **Builds** with clang; **not with TinyCC**: `third_party/lmx_c99_compact/vendor/miniz/miniz_zip.c:105` takes `<sys/utime.h>` under TinyCC as on Windows, macOS has `<utime.h>`. Not a port_*.h, so not mended.
2. **Checks**: check.sh stops at its first test — `tests/terminal.py:87` compares the terminal settings bit for bit, and macOS leaves `PENDIN` set in lflag after raw mode. With that bit masked in a scratch copy: 24 of 28 pass. Fail: `terminals` (after editing `uname suffix` in the line, the expected page is not shown, terminals.py:75), `terminal_edges` and `api` (the program does not end within 4 s of F10), `records` (the quoted path after sharing is not shown, records.py:44). L2 `window` failed once (check 40) and passed the second time.
3. **What to do otherwise**: the one change wanted now is in the test harness (mask `termios.PENDIN`), not in the program; openpty, getpeereid, RENAME_EXCL and the FIFO need nothing that these checks show beyond the two hangs above, which are not yet traced.

NOT done: opening it by hand in Terminal (panels, F3, F5, Ctrl+O, resize, Option as Esc) — no tool of mine types into Terminal.

## Platform: TinyCC on macOS and vendor miniz

`miniz_zip.c:142` includes `<sys/utime.h>` in its `__TINYC__` branch; macOS has `<utime.h>`. The vendor copy stays as it is. Compiled both ways here (miniz.c, miniz_tinfl.c, miniz_zip.c): `-DMINIZ_NO_TIME` compiles (archives then keep no modification times); or, to keep the times, a header `sys/utime.h` holding `#include <utime.h>` on an `-I` folder of the Darwin port.

## terminal_edges and api after F10 (sample, later the same day)

Both processes sat in `write` to the terminal: `NcWindow\loop\serve` → `surface\draw` → `NcConsole\cursor\finish` → `fflush` → `__write_nocancel`. Nothing hangs in the program: the harness does not read the PTY's master while it waits (`terminal.py` `close`: `app.wait(timeout=4)`; `terminal_edges.py` `until`: waiting for a file), and a PTY of macOS holds little, so the last redraw blocks. With both waits reading the master (in a scratch copy, with PENDIN masked) `api` and `terminal_edges` pass whole. `terminals` and `records` fail as before (the expected text is not on the screen).

## Second run, with Astra's mends (tree `c2a48e103b`, tool of the 218 seed)

- clang: `mac_check.sh` PASSES whole («PASS LMX Commander»), `terminals` and `records` among them (RUN-2.txt).
- TinyCC: stops in `miniaudio.h:14483: Unsupported architecture` (RUN-2-tcc.txt). Its legacy atomics are x86 only; with `-DMA_ATOMIC_LEGACY_GCC` it goes on to need `arm_neon.h` and the CoreAudio framework headers, which TinyCC does not have. Defines do not get it through on arm64 macOS: clang for this port, or a build without miniaudio.
