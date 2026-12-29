#!/usr/bin/env bash
# Linux. The producer and receiver see no reference file or reference text.
set -euo pipefail
[[ $# -ge 1 ]] || { echo "usage: bash $0 TOOL [GENERATION/lmx.c ...]" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
tool=$(realpath "$1")
shift
[[ $# -gt 0 ]] || set -- "$tool.c"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
ulimit -s 65536
mkdir -p "$work/source/test" "$work/out"
cp "$here"/{receiver,identity,c-names,control,extras,landing,print-proof}.lm2 "$work/source/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' >"$work/source/recipe.lm2"
printf 'Hand.run()\n' >"$work/source/program.lm2"
"$tool" "$work/source/recipe.lm2" "$work/source" "$work/source/program.lm2" "$work/out"
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$tool.build" "$(gcc -print-file-name=libatomic.so.1)"
"${CC:-gcc}" $CFLAGS -I"$root/third_party/sljit/sljit_src" -o "$work/out/lmx" "$work/out/lmx.c" $LIBS
(cd "$work/out" && ./lmx </dev/null) >"$work/received.c"
python3 - "$work/received.c" "$@" <<'PY'
import difflib
import hashlib
from pathlib import Path
import re
import sys
got = Path(sys.argv[1]).read_bytes()
names = ['L1EmitStmt_control_finish_check', 'Clock_size_t_now', 'Calls_entry_lexical_invoke',
         'Thread_item_entry_landed', 'Thread_raise_to_int_failed', 'Arrays_instance_space_zeroed']
for file in sys.argv[2:]:
    source = Path(file).read_bytes()
    parts = []
    for name in names:
        method = re.compile(rb'^static [a-z_ *]+ l_' + name.encode() +
                            rb'_[a-f0-9]+\(.*?\)\n\{\n(?:    .*\n)*\}\n', re.M)
        matches = method.findall(source)
        if len(matches) != 1:
            sys.exit(f"{file} has {len(matches)} definitions of {name}, expected one")
        parts.append(matches[0])
    expected = b''.join(parts)
    if got != expected:
        sys.stderr.writelines(difflib.unified_diff(
            expected.decode().splitlines(True), got.decode().splitlines(True),
            file, "receiver"))
        sys.exit("the bytes of the definitions differ")
    for name, data in zip(names, parts):
        print(f"PASS {name} {len(data)} bytes {hashlib.sha256(data).hexdigest()} {file}")
PY
