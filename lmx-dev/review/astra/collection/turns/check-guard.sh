#!/bin/bash
# bash check-guard.sh REPO TREE TOOL TABLE NEW_TEMP_DIR [case ...]
# TREE and TABLE hold the same acceptance launch drivers as TOOL.
# Defaults to every interpreter row, plus the boundary and hand-driven mail tests.
# Linux with glibc, GCC and Python 3. The checkout and the prepared 234 tree stay unchanged.
set -eu
if [ $# -lt 5 ]; then
    echo "Usage: bash $0 REPO TREE TOOL TABLE NEW_TEMP_DIR [case ...]" >&2
    exit 2
fi
root=$(realpath "$1"); tree=$(realpath "$2"); tool=$(realpath "$3")
table=$(realpath "$4"); temp=$(realpath -m "$5"); shift 5
case "$temp" in /tmp/?*) ;; *) echo 'choose a new directory under /tmp' >&2; exit 2;; esac
mkdir "$temp"
export TMPDIR=$temp LMX_GUARD="$temp/guard.so" LMX_CASE_WAY=${LMX_CASE_WAY:-short} LMX_PRODUCT_VMEM_KIB=8388608
export LMX_PACKAGES="$root/lmx-dev/libraries" LMX_LIBRARIES="$root/third_party/lmx_c99_compact/vendor"
export CPATH="$root/third_party/sljit/sljit_src${CPATH:+:$CPATH}"
export LMX_LIST_PORTION=${LMX_LIST_PORTION:-30}
export LMX_CASE_CC=${LMX_CASE_CC:-gcc}
export LMX_GUARD_INCLUDE="$root/third_party/sljit/sljit_src"
export LMX_GUARD_ATOMIC=$(gcc -print-file-name=libatomic.so.1)
test -f "$LMX_GUARD_ATOMIC"
unset LD_PRELOAD
ulimit -c 0
ulimit -s 65536
guard="$root/dev/k3-work/helper/guard"
gcc -O2 -shared -fPIC "$guard/guard.c" -o "$LMX_GUARD"
gcc -O1 "$guard/proof.c" -o "$temp/proof"
python3 - "$temp/proof" <<'PY'
import os, signal, subprocess, sys
plain = subprocess.run(sys.argv[1:]).returncode
guarded = subprocess.run(sys.argv[1:], env=dict(os.environ, LD_PRELOAD=os.environ['LMX_GUARD'])).returncode
print('proof plain, guarded', plain, guarded, flush=True)
if plain or guarded != -signal.SIGSEGV:
    sys.exit('guard failed its control')
PY
# Prepare\run with the same two sources and short recipe as tools/lm3/build.sh.
src="$temp/sources"; prog="$temp/prepare"
mkdir -p "$src/test" "$prog"
cp "$root"/tools/lm3/case/{case,prepare}.lm2 "$src/test/"
printf '%s\n' 'Prepare\run()' > "$src/program.lm2"
printf 'recipe:\n    program: test\n    product: "lmx.c"\n    checks:\n' > "$src/recipe.lm2"
timeout 900 "$tool" "$src/recipe.lm2" "$src" "$src/program.lm2" "$prog"
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$(dirname "$tool")/lmx.build"
gcc $CFLAGS -o "$prog/lmx" "$prog/lmx.c" $LMX_CSOURCES $LIBS
export PREPARED="$prog/lmx"
cp "$root"/tools/lmx_dev/{acceptance_by_tool_wsl.sh,packages.sh,target_row.sh,prepare_case.sh,win32_check.sh} "$temp/"
printf '%s\n' 'echo "$PREPARED"' > "$temp/prepare_program.sh"
# Only the three product invocations get the guard. Neither the translator
# nor the preparation program nor timeout itself may run under the guard.
python3 - "$temp/acceptance_by_tool_wsl.sh" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
s = s.replace('/tmp/k3-coder-*) ;;', '"$TMPDIR"/out) ;;')
command = '"$TCC" -B"$TCC_LIBDIR"'
if s.count(command) != 2:
    sys.exit('review the changed compiler commands')
s = s.replace(command, '"$LMX_CASE_CC" -I"$LMX_GUARD_INCLUDE"')
s = s.replace('export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0',
              'export ATOMIC="$LMX_GUARD_ATOMIC"')
s = s.replace('not built by TinyCC', 'not built by the C compiler')
lines = s.splitlines(True)
seen = []
for i, line in enumerate(lines):
    if 'timeout 120 ' in line and 'run.out' in line:
        seen.append(i+1)
        if 'ulimit -v $((1212 * 1024))' not in line:
            sys.exit('review the changed product limits')
        lines[i] = (line.replace('ulimit -v $((1212 * 1024))', 'ulimit -v "$LMX_PRODUCT_VMEM_KIB"')
                        .replace('timeout 120 ', 'timeout 120 env LD_PRELOAD="$LMX_GUARD" '))
if len(seen) != 3:
    sys.exit('review the changed product commands')
print('guard on product lines', seen)
p.write_text(''.join(lines))
PY
if [ $# -eq 0 ]; then
    mapfile -t cases < <(awk -F '\t' '
        $1 ~ /interp|^(post_form|root_turns|root_turns_three|yield_each_gc|endturn(_.*)?|collect(_.*)?)$/ { print $1 }
    ' "$table")
    [[ -n ${cases[0]:-} ]] || { echo "No matching cases in $table" >&2; exit 2; }
    set -- "${cases[@]}"
fi
bash "$temp/acceptance_by_tool_wsl.sh" "$tree" "$tool" "$temp/out" --list --table "$table" --jobs "${JOBS:-3}" "$@"
