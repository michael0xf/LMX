#!/bin/bash
# tools/lm3/case/judge_prepare.sh (helper B, 26 December 2026): the judge of the one-start preparation.
# THE CHECKOUT (CHECKOUT: the kernel data and the table) MUST LIE ON THE LINUX DISK, a git archive in /tmp: on /mnt/c the time goes to file access.
#
# For every data row of the acceptance table (tools/lmx_dev/acceptance_cases.tsv of the VM's checkout; comment and blank lines skipped) the
# OLD preparation (the repository's tools/lmx_dev/prepare_case.sh: python3 case_closure.py, and packages_write for the rows) and the NEW one
# (tools/lm3/case/prepare_case_new.sh: one call of the program LMX_PREPARE) run with the arguments and the environment that the acceptance
# gives its preparation (acceptance_by_tool_wsl.sh, lines 88-113 and 140-150). Each run has its own fresh folder for its row.
# A row is IDENTICAL when the two exit codes are equal, `diff -r` of the two sources folders is empty, and the two rows files
# (<sources>.packages, which lies beside the sources folder, not inside it) are equal by cmp, and the messages (stdout and stderr, byte for
# byte) are equal too: a refusal must give the same words and the same exit code. The times are the wall-clock of each run (date +%s%N).
#
# Usage, inside WSL Ubuntu, through the room queue:
#   LMX_PREPARE=/tmp/lm3-tools/own/prepare-pk bash judge_prepare.sh <run tag> [all|nopkg]
#   nopkg: only the rows that the acceptance gives no packages (the note does not begin `packages: NAME;`, so LMX_CASE_PACKAGES is empty).
#   LIMIT=n in the environment: only the first n judged rows (a smoke run).
#   PART=k PARTS=n in the environment: only the rows whose place in the table (counted from 1, data rows only) is k modulo n, so that n
#   parts run side by side, each with its own run tag (the eight-part run of 26 December 2026: PART=k PARTS=8 for k = 1..8, with its own
#   SUMMARY and DIFFER). TABLE=file in the environment: another table in place of the checkout's acceptance_cases.tsv.
#   LMX_PREPARE must be the program with the package rows (prepare-pk); the new side runs with LMX_CASE_CLOSURE unset, so every row uses it.
#   SUMMARY, DIFFER, OUT: the outputs (default /tmp/judge-prep/summary.txt, /tmp/judge-prep/differ.txt, /tmp/judge-prep).
# Outputs: the summary, the differing rows, and /tmp/judge-prep/rows-<tag>.tsv (one line a row: n, name, file, packages, exit old, exit new,
# diff -r status, rows-file status, identical, messages equal, ms old, ms new).
# Folders: /tmp/k3-coder-judge-prep-old/<tag>/<n>_<name>/ and /tmp/k3-coder-judge-prep-new/<tag>/<n>_<name>/, one fresh pair a row.
# The folders of the first ten judged rows stay for inspection; the others are removed when judged.
set -u
TAG=${1:?usage: judge_prepare.sh <run tag> [all|nopkg]}
MODE=${2:-all}
case "$TAG" in ''|*[!A-Za-z0-9_-]*) echo "the run tag takes letters, digits, _ and - only" >&2; exit 2 ;; esac
case "$MODE" in all|nopkg) ;; *) echo "the mode is all or nopkg, not $MODE" >&2; exit 2 ;; esac
CHECKOUT=${CHECKOUT:-/tmp/k3-tree-opus-j220}
TABLE=${TABLE:-$CHECKOUT/tools/lmx_dev/acceptance_cases.tsv}
KERNEL3=$CHECKOUT/lmx-dev/kernel-3
REPO=${REPO:-/mnt/c/Nyasha_Planet/LMX}
OLD_PREP=$REPO/tools/lmx_dev/prepare_case.sh
NEW_PREP=$REPO/tools/lm3/case/prepare_case_new.sh
NEW_TOOLS=$REPO/tools/lmx_dev
PROG=${LMX_PREPARE:-}
OUT=${OUT:-/tmp/judge-prep}
SUMMARY=${SUMMARY:-$OUT/summary.txt}
DIFFER=${DIFFER:-$OUT/differ.txt}
ROWS=$OUT/rows-$TAG.tsv
LIST=$OUT/list-$TAG.tsv
OLD_ROOT=/tmp/k3-coder-judge-prep-old/$TAG
NEW_ROOT=/tmp/k3-coder-judge-prep-new/$TAG
KEEP=10
LIMIT=${LIMIT:-0}
# PART=k PARTS=n: only the rows whose place in the table (counted from 1) is k modulo n, so that n parts run side by side (the rows are the same)
PARTS=${PARTS:-1}
PART=${PART:-1}
allidx=0
# the acceptance's environment for its preparation: the C libraries of the checkout, unless the caller names them
export LMX_LIBRARIES=${LMX_LIBRARIES:-$CHECKOUT/third_party/lmx_c99_compact/vendor}
[ -f "$TABLE" ] && [ -d "$KERNEL3/tests" ] || { echo "no table $TABLE or no $KERNEL3/tests" >&2; exit 2; }
[ -x "$PROG" ] || { echo "LMX_PREPARE is not an executable program: '$PROG'" >&2; exit 2; }
[ -f "$OLD_PREP" ] && [ -f "$NEW_PREP" ] || { echo "no old or new preparation under $REPO" >&2; exit 2; }
mkdir -p "$OUT" "$OLD_ROOT" "$NEW_ROOT" || exit 2
CR=$(printf '\r')
TAB=$(printf '\t')
grep -v '^#' "$TABLE" | grep . > "$LIST"
total=$(wc -l < "$LIST")
: > "$ROWS"
: > "$DIFFER"
idx=0
skipped=0
sum_old=0
sum_new=0
while IFS= read -r row; do
    row=${row%"$CR"}
    [ -n "$row" ] || continue
    allidx=$((allidx + 1))
    [ $(( (allidx - 1) % PARTS )) -eq $((PART - 1)) ] || continue
    IFS="$TAB" read -r name file entry expected note <<ROW
$row
ROW
    entry=$(printf '%s' "$entry" | tr -d '\r')
    expected=$(printf '%s' "$expected" | tr -d '\r')
    # LMX_CASE_PACKAGES as the acceptance sets it from the note (one.sh)
    pkgs=
    case "${note:-}" in "packages: "*";"*) pkgs=${note#packages: }; pkgs=${pkgs%%;*} ;; esac
    if [ "$MODE" = nopkg ] && [ -n "$pkgs" ]; then skipped=$((skipped + 1)); continue; fi
    if [ "$LIMIT" -gt 0 ] && [ "$idx" -ge "$LIMIT" ]; then break; fi
    idx=$((idx + 1))
    tag=$(printf '%04d_%s' "$idx" "$(printf '%s' "$name" | tr -c 'A-Za-z0-9_.-' '_')")
    od=$OLD_ROOT/$tag
    nd=$NEW_ROOT/$tag
    mkdir "$od" && mkdir "$nd" || { echo "the folder of row $idx is not fresh: $tag" >&2; exit 2; }
    # the old preparation: the acceptance's call, `sh prepare_case.sh <KERNEL3> <sources> <KERNEL3/tests/file> <entry>`, with no LMX_DEV_TOOLS
    s=$(date +%s%N)
    (cd "$od" && env -u LMX_CASE_CLOSURE -u LMX_CASE_KERNEL -u LMX_CASE_WAY -u LMX_PACKAGES -u LMX_DEV_TOOLS \
        LMX_CASE_PACKAGES="$pkgs" sh "$OLD_PREP" "$KERNEL3" "$od/sources" "$KERNEL3/tests/$file" "$entry") \
        > "$od/prepare.out" 2> "$od/prepare.err" < /dev/null
    rc_old=$?
    e=$(date +%s%N)
    ms_old=$(( (e - s) / 1000000 ))
    # the new preparation: the same call, with its tools folder for the packages.sh it sources and the program it runs
    s=$(date +%s%N)
    (cd "$nd" && env -u LMX_CASE_CLOSURE -u LMX_CASE_KERNEL -u LMX_CASE_WAY -u LMX_PACKAGES \
        LMX_DEV_TOOLS="$NEW_TOOLS" LMX_PREPARE="$PROG" LMX_CASE_PACKAGES="$pkgs" \
        sh "$NEW_PREP" "$KERNEL3" "$nd/sources" "$KERNEL3/tests/$file" "$entry") \
        > "$nd/prepare.out" 2> "$nd/prepare.err" < /dev/null
    rc_new=$?
    e=$(date +%s%N)
    ms_new=$(( (e - s) / 1000000 ))
    # the verdict: the sources folders by diff -r (a folder that only one side made differs), the rows files by cmp
    dstat=0
    if [ -d "$od/sources" ] || [ -d "$nd/sources" ]; then
        diff -r "$od/sources" "$nd/sources" > "$od/sources.diff" 2>&1
        dstat=$?
    fi
    pstat=0
    if [ -f "$od/sources.packages" ] || [ -f "$nd/sources.packages" ]; then
        cmp -s "$od/sources.packages" "$nd/sources.packages"
        pstat=$?
    fi
    # the messages (stdout and stderr, byte for byte) are part of the verdict now: a refusal must give the same words and the same code
    msg=1
    cmp -s "$od/prepare.err" "$nd/prepare.err" || msg=0
    cmp -s "$od/prepare.out" "$nd/prepare.out" || msg=0
    same=0
    if [ "$rc_old" = "$rc_new" ] && [ "$dstat" = 0 ] && [ "$pstat" = 0 ] && [ "$msg" = 1 ]; then same=1; fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$idx" "$name" "$file" "${pkgs:--}" "$rc_old" "$rc_new" \
        "$dstat" "$pstat" "$same" "$msg" "$ms_old" "$ms_new" >> "$ROWS"
    sum_old=$((sum_old + ms_old))
    sum_new=$((sum_new + ms_new))
    if [ "$same" = 0 ] || [ "$msg" = 0 ]; then
        {
            printf '== row %s %s | file %s | packages %s | exit old %s new %s | sources diff -r %s | rows file %s | identical %s | messages equal %s\n' \
                "$idx" "$name" "$file" "${pkgs:--}" "$rc_old" "$rc_new" "$dstat" "$pstat" "$same" "$msg"
            echo "   old stderr (first 3 lines):"
            head -n 3 "$od/prepare.err" | sed 's/^/     /'
            echo "   new stderr (first 3 lines):"
            head -n 3 "$nd/prepare.err" | sed 's/^/     /'
            if [ -f "$od/sources.diff" ] && [ "$dstat" != 0 ]; then
                echo "   diff -r old new (first 20 lines):"
                head -n 20 "$od/sources.diff" | sed 's/^/     /'
            fi
        } >> "$DIFFER"
    fi
    # the first ten rows keep their folders for inspection; the rest go when judged
    if [ "$idx" -gt "$KEEP" ]; then
        case "$od" in "$OLD_ROOT"/*) rm -rf "$od" ;; esac
        case "$nd" in "$NEW_ROOT"/*) rm -rf "$nd" ;; esac
    fi
done < "$LIST"
{
    echo "judge of the one-start preparation (helper B): run $TAG, mode $MODE"
    echo "when: $(date '+%Y-%m-%d %H:%M:%S %Z')"
    echo "table: $TABLE, $total data rows (comment and blank lines skipped)"
    echo "old preparation: $OLD_PREP sha256 $(sha256sum "$OLD_PREP" | cut -c1-16)"
    echo "new preparation: $NEW_PREP sha256 $(sha256sum "$NEW_PREP" | cut -c1-16); LMX_DEV_TOOLS=$NEW_TOOLS"
    echo "program: LMX_PREPARE=$PROG sha256 $(sha256sum "$PROG" | cut -c1-16)"
    echo "KERNEL3=$KERNEL3; LMX_LIBRARIES=$LMX_LIBRARIES; LIMIT=$LIMIT"
    echo "rows judged: $idx; rows left out by mode $MODE (their note gives packages): $skipped"
    awk -F'\t' '
        { n++ }
        $9 == 1 { same++ }
        $10 == 0 { msgdiff++ }
        $5 != $6 { rcdiff++ }
        $7 != 0 { srcdiff++ }
        $8 != 0 { pdiff++ }
        { so += $11; sn += $12 }
        END {
            printf "identical: %d\n", same + 0
            printf "different: %d\n", n - (same + 0)
            printf "messages differ (in the verdict since 26 December): %d\n", msgdiff + 0
            printf "exit codes differ: %d; sources differ (diff -r): %d; rows file differs (cmp): %d\n", rcdiff + 0, srcdiff + 0, pdiff + 0
            printf "oldSeconds: %.3f\n", so / 1000
            printf "newSeconds: %.3f\n", sn / 1000
        }' "$ROWS"
    echo "exit codes, old: $(cut -f5 "$ROWS" | sort | uniq -c | awk '{ printf "%s x%s; ", $2, $1 }')"
    echo "exit codes, new: $(cut -f6 "$ROWS" | sort | uniq -c | awk '{ printf "%s x%s; ", $2, $1 }')"
    echo "folders kept for rows 1-$KEEP: $OLD_ROOT/ and $NEW_ROOT/"
    echo "rows table: $ROWS; differing rows and messages: $DIFFER"
} > "$SUMMARY"
cat "$SUMMARY"
