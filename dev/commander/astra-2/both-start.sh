#!/bin/sh
# Run from the repository root on Linux. Use a Tool built from seed/linux.
set -eu
[ "$#" = 1 ] || { echo 'Usage: sh both-start.sh /absolute/path/to/lmx' >&2; exit 2; }
TOOL=$(realpath "$1")
[ -x "$TOOL" ] && [ -s "$TOOL.lmx" ] || exit 2
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
export TOOL CC=gcc LMX_DB_CLIENTS=0 LMX_START=full
cat >"$work/compare" <<'PROBE'
#!/bin/sh
set -eu
# Use exactly the staged modules of each product for both translations.
grep -qx '    start: full' "$1"
"$TOOL" "$@"
test -s "$4/lmx.lmx"
base=$(dirname "$4")
mkdir "$base/without"
sed 's/^    start: full$/    start: compact/' "$1" >"$base/without/recipe.lm2"
exec "$TOOL" "$base/without/recipe.lm2" "$2" "$3" "$base/without"
PROBE
chmod +x "$work/compare"
probe() {
    method=$1
    shift
    rc=0
    sh "$@" >"$work/output" 2>&1 || rc=$?
    cat "$work/output"
    test "$rc" = 15
    grep -Fqx 'the recipe says start: compact, and here the program asks the graph of the kernel' "$work/output"
    grep -Fqx "in $method" "$work/output"
}
probe 'Embedded\request\run' lmx-dev/libraries/install/build.sh "$work/compare" "$work/sdk" sdk
probe 'NcWindow\app\run' docs/com.mtk.map/lmx_commander/native/build.sh "$work/compare" "$work/commander"
echo 'PASS: both full recipes translated, both translations without the kernel graph refused.'
