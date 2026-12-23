#!/bin/sh
# throws_cases.sh NAME: mac-haiku's tests of throws and catch, and my rows of the interpreter, by the build build/texts/NAME
cd "$(git rev-parse --show-toplevel)" || exit 2; B=$PWD/build/texts; G=$B/$1/gen; F=$B/$1.tc; O=$B/$1.tcout
[ -x "$G/3/lmx" ] || { echo "no build $1"; exit 2; }
rm -rf "${F:?}" "${O:?}" "${O:?}.work"; mkdir -p "$F/3"; cp "$G"/3/lmx* "$F/3/"; cp -R "$G/sources" "$F/sources"
cp dev/k3-work/texts/kernel-3/tests/interpreter_check.lm2 "$F/sources/tests/"
T=dev/k3-work/mac-haiku/kernel-3/tests; grep '^interpreter_check	' tools/lmx_dev/acceptance_cases.tsv > "$F/table.tsv"; N=interpreter_check
for f in $T/*throw*.lm2 $T/*catch*.lm2; do
    b=$(basename "$f" .lm2); [ -s "$f" ] || continue; case " $N " in *" $b "*) continue;; esac
    cp "$f" "$F/sources/tests/"; m=$(grep -m1 -o '^[A-Z][A-Za-z]*' "$f")
    case $b in refused_throws_expression) e=refused:15;; refused_*) e=refused:11;; *) e=0;; esac
    printf '%s\t%s.lm2\t%s\\run\t%s\tthrows\n' "$b" "$b" "$m" "$e" >> "$F/table.tsv"; N="$N $b"
done
python3 dev/k3-work/texts/window/window.py run --jobs 2 --minutes 3 "texts: the tests of throws, $1" -- sh dev/k3-work/texts/texts_acceptance.sh "$F" "$O" --jobs 2 --table "$F/table.tsv" $N > "$O.txt" 2>&1
grep '|' "$O.txt" | cut -c1-200; tail -2 "$O.txt" | cut -c1-200
for d in "$O"/*/; do grep -q PASS "$d/result.tsv" 2>/dev/null || { echo "--- $(basename "$d")"; tail -n 5 "$d/tool.out" "$d/run.out" 2>/dev/null | cut -c1-220; }; done
