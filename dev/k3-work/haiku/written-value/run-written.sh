#!/bin/sh
# run-written.sh (haiku, 28 Dec 2026; opus: the written value of a declaration is one method, asked by the walk and by the interpreter).
# Runs in WSL through room_wsl_q.sh only. The tree is a copy of join229 with apply_decl_value.py and apply_written_value.py applied (made on Windows
# in the scratchpad folder `uncalled/wv`); it gets the two rows of decl-value/decl_rows.tsv and the two tests. The fast check takes the ready tool of 229
# (a folder with lmx and lmx.lmx), translates the changed sources, builds the three generations and runs the two named cases. It detaches itself:
# its log is /tmp/k3-coder-fast-haiku-written/log, its last line FAST-DONE.
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/wv
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/decl-value
W=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/written-value
TOOLDIR=/tmp/k3-opus-tool229b
D=/tmp/k3-haiku-written
T=$D/tree
TAB=$(printf '\t')
rm -rf "$D"
mkdir -p "$T" || exit 2
test -f "$TOOLDIR/lmx" && test -f "$TOOLDIR/lmx.lmx" || { echo "no ready tool folder at $TOOLDIR"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
mkdir -p "$T/lmx-dev/kernel-3/tests" || exit 2
cp "$H/decl_gives.lm2" "$H/decl_s3215.lm2" "$T/lmx-dev/kernel-3/tests/" || { echo "copy of the tests failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
while IFS= read -r line; do
    n=${line%%$TAB*}; rest=${line#*$TAB}; e=${rest%%$TAB*}; en=${rest#*$TAB}
    printf '%s\t%s\t%s\t%s\t%s\n' "$n" "$n.lm2" "$en" "$e" 'written value, 28 Dec' >> "$C"
done < "$H/decl_rows.tsv"
cd "$T" || exit 2
bash tools/lmx_dev/fast_check_wsl.sh haiku-written "$T" "$TOOLDIR" decl_s3215 decl_gives
echo "fast check started $(date +%H:%M:%S) from $W"
