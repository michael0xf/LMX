#!/bin/sh
# Offline check of the native Commander release, before ZIP creation.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh check-db.sh KIT' >&2; exit 2; }
kit=$(cd "$1" && pwd -P)
if [ ! -s "$kit/licenses/DB-NOTICES.txt" ]; then
    echo 'Missing database client notices in the full kit.' >&2
    exit 1
fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
env -i LC_ALL=C HOME="$work" LMX_KIT_HOME="$work/profile" TERM=dumb PATH=/nonexistent \
    "$kit/terminal/lmx_commander" --db-clients </dev/null >"$work/result"
if ! grep -E '^MySQL .+, PostgreSQL .+, MongoDB .+$' "$work/result"; then
    cat "$work/result" >&2
    echo 'Missing database clients in the full kit.' >&2
    exit 1
fi
