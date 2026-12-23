#!/bin/sh
# throws_cases.sh NAME [case ...], JOBS=4 places at a time, only the cases named where some are: mac-haiku's tests of throws and catch, and my rows of the interpreter, by the build build/texts/NAME
cd "$(git rev-parse --show-toplevel)" || exit 2; B=$PWD/build/texts; G=$B/$1/gen; F=$B/$1.tc${TAG:-}; O=$B/$1.tcout${TAG:-}
[ -x "$G/3/lmx" ] || { echo "no build $1"; exit 2; }
rm -rf "${F:?}" "${O:?}" "${O:?}.work"; mkdir -p "$F/3"; cp "$G"/3/lmx* "$F/3/"; cp -R "$G/sources" "$F/sources"
cp dev/k3-work/texts/kernel-3/tests/interpreter_check.lm2 "$F/sources/tests/"
T=dev/k3-work/mac-haiku/kernel-3/tests; grep '^interpreter_check	' tools/lmx_dev/acceptance_cases.tsv > "$F/table.tsv"; N=interpreter_check
for f in $T/*throw*.lm2 $T/*catch*.lm2 dev/k3-work/texts/kernel-3/tests/*throws*.lm2 ${EXTRA:-}; do
    b=$(basename "$f" .lm2); [ -s "$f" ] || continue; case " $N " in *" $b "*) continue;; esac
    # where cases are named, only their files go into the folder: two tests may bear one name of a Structure
    [ $# -lt 2 ] || case " $* " in *" $b "*) ;; *) continue;; esac
    cp "$f" "$F/sources/tests/"; m=$(cat dev/k3-work/mac-haiku/ACCEPTANCE-ROWS-throws*.tsv tools/lmx_dev/acceptance_cases.tsv 2>/dev/null | awk -F'\t' -v b="$b" '$1==b{sub(/\\run$/,"",$3); print $3; exit}'); [ -n "$m" ] || m=$(awk '/^[A-Z][A-Za-z0-9]*:/{n=$1} /^    run:/{m=n} END{sub(/:/,"",m); print m}' "$f")
    case $b in refused_throws_unsure|refused_throws_ring) e=refused:15;; refused_*) e=refused:11;; *) e=0;; esac
    # the row of the test decides where it has one
    r=$(cat dev/k3-work/mac-haiku/ACCEPTANCE-ROWS-throws*.tsv 2>/dev/null | awk -F'\t' -v b="$b" '$1==b{print $4; exit}'); [ -z "$r" ] || e=$r
    printf '%s\t%s.lm2\t%s\\run\t%s\tthrows\n' "$b" "$b" "$m" "$e" >> "$F/table.tsv"; N="$N $b"
done
J=${JOBS:-4}; shift; [ $# -eq 0 ] || N="$*"
# a name that is no case is told before the run waits for its places
for c in $N; do cut -f1 "$F/table.tsv" | grep -qx "$c" || { echo "no case $c"; exit 2; }; done
python3 dev/k3-work/texts/window/window.py run --jobs $J --minutes 2 "texts: the tests of throws" -- sh dev/k3-work/texts/texts_acceptance.sh "$F" "$O" --jobs $J --table "$F/table.tsv" $N > "$O.txt" 2>&1
grep '|' "$O.txt" | cut -c1-200; tail -2 "$O.txt" | cut -c1-200
for d in "$O"/*/; do grep -q PASS "$d/result.tsv" 2>/dev/null || { echo "--- $(basename "$d")"; tail -n 5 "$d/tool.out" "$d/run.out" 2>/dev/null | cut -c1-220; }; done
