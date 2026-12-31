#!/bin/sh
set -eu
cd /tmp/lmx-ports/terminal-riscv
timeout 200 script -q -c 'env TERM=dumb /home/mtk/.local/opt/qemu/usr/bin/qemu-riscv64-static ./lmx_commander' qemu-pty.typescript
echo rc=$?
wc -c qemu-pty.typescript
tail -c 1500 qemu-pty.typescript
