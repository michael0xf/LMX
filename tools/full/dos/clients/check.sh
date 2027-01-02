#!/bin/sh
# Release input is a ZIP plus target headers. No archive from the build
# tree participates in the release link, including runtime dependencies.
set -eu
[ "$#" -ge 3 ] || { echo 'usage: check.sh ZIP WORK OUT [--fat16]' >&2; exit 2; }
zip=$1
work=$2
out=$3
shift 3
here=$(cd "$(dirname "$0")" && pwd)
if [ -z "${NOISE_SYS:-}" ]; then
    NOISE_SYS=$work/netlib/NOISE386.SYS
fi
[ -f "$NOISE_SYS" ] || { echo "Set NOISE_SYS to the NOISE386.SYS driver" >&2; exit 2; }
export NOISE_SYS
python3 -B "$here/check.py" "$zip" "$work/bare/recipe/collection" "$out" \
    --headers "$work" "$@"
