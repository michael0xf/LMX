#!/bin/sh
# objdump -p also prints the unwind and relocation tables, up to tens of
# megabytes. Keep the import table within check.command's 4 MiB bound.
set -eu
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
objdump -p "$1" >"$tmp"
awk '/^The Import Tables/ { table=1; next } /^The / { table=0 } table' "$tmp"
