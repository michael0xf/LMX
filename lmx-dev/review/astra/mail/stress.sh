#!/usr/bin/env bash
# From the repository root with a built tool, or with the seed and LMX_KERNEL pointing to a source kernel.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
tool=$(realpath "$1")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
mkdir "$work/src" "$work/out" "$work/src/test"
case "${2:-stress}" in
    stress) file=stress; entry=Stress ;;
    idle) file=idle; entry=IdleActors; METER_POST=0 ;;
    gate-close) file=gate-close; entry=GateClose; METER_POST=0 ;;
    handoff) file=handoff/handoff; entry=HandoffCheck; METER_POST=0 ;;
    *) echo "Usage: $0 TOOL [stress | gate-close | idle | handoff]" >&2; exit 2 ;;
esac
cp "$here/$file.lm2" "$work/src/test/probe.lm2"
components=
if [ -n "${LMX_KERNEL:-}" ]; then
    mkdir "$work/src/kernel"
    cp "$LMX_KERNEL"/*.lm2 "$work/src/kernel/"
    components=$'    components: kernel\n'
fi
printf 'recipe:\n%s    packages: test\n    product: "lmx.c"\n    checks:\n' "$components" > "$work/src/recipe.lm2"
printf '%s.run()\n' "$entry" > "$work/src/program.lm2"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$work/out"
cd "$work/out"
unset STRESS_COUNT
${CC:-gcc} $CFLAGS ${STRESS_FLAGS:--O0} -o lmx lmx.c $LIBS
if command -v timeout >/dev/null; then
    timeout 120 ./lmx
else
    ./lmx
fi
if [ "${METER_POST:-0}" = 1 ]; then
    test "$(uname -sm)" = "Linux x86_64"
    gcc $CFLAGS -O0 -mno-red-zone -S -o count.s lmx.c
    python3 "$here/count-post.py"
    gcc -no-pie -o counted counted.s $LIBS
    cp lmx.lmx counted.lmx
    STRESS_COUNT=1 ./counted >post-count.log
    grep -E '^post meter: accept=[1-9][0-9]* take=[1-9][0-9]* sent=1000 taken=1000$' post-count.log
fi
