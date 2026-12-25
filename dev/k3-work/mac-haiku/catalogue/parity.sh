#!/bin/sh
# dev/k3-work/mac-haiku/catalogue/parity.sh REFERENCE.sqlite NEW.sqlite (mac-haiku, 25 December 2026): the parity check of two catalogue
# databases, table by table, through compare() of tools/lmx_dev/catalogue.py (parity.py). Exit 0 when every table is equal (green);
# 1 when one differs, with the first differing rows printed, table and key first (red); 2 when a file is missing or not a catalogue.
#   sh dev/k3-work/mac-haiku/catalogue/parity.sh build/mac-haiku/catalogue/reference/program/build.sqlite NEW.sqlite
set -u
[ $# = 2 ] || { echo "usage: parity.sh REFERENCE.sqlite NEW.sqlite" >&2; exit 2; }
HERE=$(cd "$(dirname "$0")" && pwd) || exit 2
exec python3 -B "$HERE/parity.py" "$1" "$2"
