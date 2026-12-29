#!/usr/bin/env bash
# Run from the repository root. Pass the bootstrap tool and a kernel-3 directory containing kernel/ and tests/.
set -eu
seed=$(realpath "$1")
tree=$(realpath "$2")
runs=${3:-1}
case "$runs" in ''|*[!0-9]*|0) echo "Positive run count required" >&2; exit 2;; esac
. tools/lmx_dev/target_row.sh
lmx_target "$seed.build" ""
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/src/kernel" "$work/src/test" "$work/out"
cp "$tree/kernel/"*.lm2 "$work/src/kernel/"
{
    echo 'include: "<stdlib.h>"'
    cat "$tree/tests/post_node.lm2" "$tree/tests/post_values.lm2"
    cat <<'LMX'
ExitTest:
    return: int
    run:
        if: c.getenv("DO_NODE") != 0
            return: PostNode\run()
        return: PostValues\turn()
LMX
} >"$work/src/test/probe.lm2"
cat >"$work/src/recipe.lm2" <<'LMX'
recipe:
    components: kernel
    packages: test
    product: "lmx.c"
    checks:
LMX
echo 'ExitTest.run()' >"$work/src/program.lm2"
cd "$work/out"
"$seed" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/out"
if ! grep -Eq 'Calls_method_to_ref_lmx_running_[^(]*\("turned"\)' lmx.c; then
    echo "This build did not generate the graph-dependent entry for turned" >&2
    exit 2
fi
${CC:-gcc} $CFLAGS -O0 -o lmx lmx.c $LIBS
run_exit_test() {
    if command -v timeout >/dev/null; then timeout 30 ./lmx; else ./lmx; fi
}
unset DO_NODE
for ((i=0;i<runs;i++)); do run_exit_test; done
export DO_NODE=1
run_exit_test
printf 'root exit: %s post_values, 1 post_node PASS\n' "$runs"
