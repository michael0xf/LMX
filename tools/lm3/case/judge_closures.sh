#!/bin/sh
# tools/lm3/case/judge_closures.sh (helper, 26 December 2026): THE CLOSURE JUDGE, the kept list that replaces case_closure.py and its comparison. The
# closure of every case of kernel-3 is taken by the preparation program, one stream: every .lm2 file of lmx-dev/kernel-3/tests and of
# lmx-dev/kernel-3/programs, in their subfolders too (programs/book, tests/single, tests/control, tests/family and the rest), except the module
# folders (*.inc). Each file is a case of its own folder, with its own name as the first file and no library, as prepare_case.sh gives it.
# For each file a line `== tests/<path>` (or programs/<path>), the names the program prints (one a line), and `exit <code>`. A program that does
# not give exit 0 stops the judge with exit 2: a stream of failures is never written or compared (26 December: the first list held 1360 failures
# of 'does not start'). The order is the C collation (LC_ALL=C), so it does not depend on the host's locale.
# The stream is compared by cmp with tools/lm3/case/CLOSURES-20261226.tsv, the kept list.
#   sh judge_closures.sh [PROGRAM] [--write]
#   PROGRAM: the preparation program (default: LMX_PREPARE, else prepare_program.sh's kept one). --write: the stream is written to the kept list (for a
#   closure that changes on purpose, with its reason in the commit); without it the stream is compared.
# Exit 0 equal (or written); 1 different (the first differing lines on standard error); 2 cannot, or a program did not give exit 0.
set -u
LC_ALL=C
export LC_ALL
here=$(cd "$(dirname "$0")" && pwd) || exit 2
REPO=${LMX_REPO:-$(cd "$here/../../.." && pwd)} || exit 2
# the kernel's folder: the names it has are never taken from the judged folder (26 December, the program's kernel word)
judge_kernel=$(cd "$REPO/lmx-dev/kernel-3/kernel" && pwd) || exit 2
K3=$REPO/lmx-dev/kernel-3
KEPT=$here/CLOSURES-20261226.tsv
prog=
write=0
for judge_arg in "$@"; do
    case $judge_arg in
        --write) write=1 ;;
        *) prog=$judge_arg ;;
    esac
done
[ -n "$prog" ] || prog=${LMX_PREPARE:-}
[ -n "$prog" ] || prog=$(sh "$REPO/tools/lmx_dev/prepare_program.sh") || exit 2
[ -x "$prog" ] || { echo "judge_closures: no executable program: $prog" >&2; exit 2; }
[ -f "$prog.lmx" ] || { echo "judge_closures: the program has no text beside it: $prog.lmx" >&2; exit 2; }
[ -d "$K3/tests" ] && [ -d "$K3/programs" ] || { echo "judge_closures: no tests or programs folder under $K3" >&2; exit 2; }
out=$(mktemp) || exit 2
list=$out.list
trap 'rm -f "$out" "$list"' EXIT
count=0
failed=0
for judge_top in tests programs; do
    judge_root=$(cd "$K3/$judge_top" && pwd) || exit 2
    # the case files of this folder, its subfolders included, the module folders (*.inc) left out; sorted in the C collation
    (cd "$judge_root" && find . -type f -name '*.lm2' ! -path '*.inc/*' | sed 's#^\./##' | sort) > "$list" || exit 2
    while read -r judge_rel; do
        [ -n "$judge_rel" ] || continue
        judge_dir=$(cd "$judge_root/$(dirname "$judge_rel")" && pwd) || exit 2
        judge_file=$(basename "$judge_rel")
        count=$((count + 1))
        printf '== %s/%s\n' "$judge_top" "$judge_rel" >> "$out"
        printf '%s\n' "$judge_dir" "$judge_file" "-" "-" "linux" "-" "$judge_kernel" "0" | "$prog" >> "$out" 2>&1
        rc=$?
        printf 'exit %s\n' "$rc" >> "$out"
        [ "$rc" = 0 ] || failed=$((failed + 1))
    done < "$list"
done
[ "$count" -gt 0 ] || { echo "judge_closures: no .lm2 file under $K3/tests or $K3/programs" >&2; exit 2; }
if [ "$failed" -gt 0 ]; then
    echo "judge_closures: $failed of $count programs did not give exit 0: nothing is written or compared. The first failures:" >&2
    grep -B 2 '^exit [^0]' "$out" | head -n 9 >&2
    exit 2
fi
if [ "$write" = 1 ]; then
    cp "$out" "$KEPT" || exit 2
    echo "judge_closures: $count files written to $KEPT"
    exit 0
fi
[ -f "$KEPT" ] || { echo "judge_closures: no kept list $KEPT (write it with --write)" >&2; exit 2; }
if cmp -s "$out" "$KEPT"; then
    echo "judge_closures: $count files, the closures are equal to the kept list"
    exit 0
fi
echo "judge_closures: $count files, the closures DIFFER from the kept list (first lines of the difference):" >&2
diff "$KEPT" "$out" | head -n 20 >&2
exit 1
