#!/usr/bin/env bash
# Compile the check against a tool built with input.patch. On Linux.
set -euo pipefail
ulimit -s 65536
tool=$(realpath "${1:?usage: check.sh TOOL [KERNEL_DIR]}")
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LMX_DEADLINE_DOCUMENT="$work/input.lm2"
if [[ $# == 2 ]]; then
    export LC_ALL=C
    for file in "$2"/*.lm2; do cat "$file"; echo; done >"$LMX_DEADLINE_DOCUMENT"
else
    printf 'x: 1\n' >"$LMX_DEADLINE_DOCUMENT"
fi
cd "$work"
mkdir -p src/test out
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' >src/recipe.lm2
cp "$here/input-check.lm2" src/test/input_check.lm2
printf 'InputCheck.run()\n' >src/program.lm2
timeout 360 "$tool" "$PWD/src/recipe.lm2" "$PWD/src" "$PWD/src/program.lm2" "$PWD/out"
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$tool")/lmx.build" "${LMX_ATOMIC:-}"
source_c=out/lmx.c
if [[ ${LMX_INPUT_TRACE:-0} == 1 ]]; then
    # Observe the actual argument at the point the service has taken the letter.
    # Before take(), the message still stands in a separate arena.
    source_c=out/probe.c
    sed '/^static unsigned long l_Schedule_current_setting_value_put_.*)$/ {n;a\    if (key == 1) fprintf(stderr,"setting %llu\\n",value);
    }
    /^static unsigned long l_Schedule_bytes_rate_base_limit_.*)$/ {n;a\    if (rate == 1) fprintf(stderr,"words %zu\\n",bytes);
    }' out/lmx.c > "$source_c"
fi
"${CC:-gcc}" $CFLAGS -I"$root/third_party/sljit/sljit_src" -o out/lmx "$source_c" $LIBS
timeout 120 "$PWD/out/lmx" 2>&1 | tee result
if [[ ${LMX_INPUT_TRACE:-0} == 1 ]]; then
    awk '
        /^words / { expected = int(($2 + 999) / 1000); if (expected < 1000) expected = 1000 }
        /^setting / && expected {
            if ($2 != expected) exit 1
            ++seen
            last = $2
            expected = 0
        }
        END { if (seen != 2 || last != 1000) exit 1 }
    ' result
fi
echo "PASS input deadlines, two queued requests and two writes"
