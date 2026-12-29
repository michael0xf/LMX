#!/bin/sh
# the pinned TinyCC of the acceptance and of run_one_program.sh, with its library folder (helper, 28 December 2026)
exec /home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc -B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc "$@"
