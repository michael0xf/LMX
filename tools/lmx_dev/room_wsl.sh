#!/bin/bash
# room_wsl.sh (haiku, 24 December 2026): the room of WSL runs is room_wsl_q.sh (the queue of the small places: tickets in the order
# of coming, five places by default, a waiter whose process is gone drops its ticket). This file stays one line, so that the
# callers of the old name keep working; the usage and the environment are the same as in room_wsl_q.sh.
exec bash "$(dirname "$0")/room_wsl_q.sh" "$@"
