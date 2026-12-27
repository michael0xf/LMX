#!/bin/sh
# hunt227_third.sh (haiku, 27 Dec 2026): the third room job of the 227 trial (three jobs at a time): first the memcheck of walk_check (Opus's
# question: whose memory are the unreadable form names), then the `& 63U` tool on the 201-row sample of the table, against p227 (the rows of
# p227 are in its whole-table run). Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_third.sh
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
sh "$HERE/hunt227_memcheck.sh"
sh "$HERE/hunt227_table.sh" m227 m227-s201 sample
echo "third done $(date '+%H:%M:%S')"
