# The acceptance files of the table through the counting tool, translation only, in parts side by side.
#   sh dev/k3-work/mac-numbers/axcount/table.sh OUTDIR PARTS [FIRST [LAST]]     (from the root of the checkout, through window.py --jobs PARTS)
# ONLY=names: the files the text filter keeps (prefilter.py: only there can the count of names find anything); ONLY=rest: the others (the
# count of shapes still needs them). Without ONLY every file.
# FIRST..LAST (from 1): the rows of the list to run, so that a run can be stopped between portions. OUTDIR under build/<agent>/, must not exist.
set -u
[ -n "${2:-}" ] || { sed -n 2,4p "$0"; exit 2; }
ROOT=$PWD
A=${LMX_COUNT_TOOL:-$ROOT/build/mac-numbers/axc}
mkdir "$1" || exit 2
D=$(cd "$1" && pwd)
REL=${A#"$ROOT"/}
awk -F'\t' -v dir="$REL/tree/lmx-dev/kernel-3/tests" 'NF>=4 && $1!~/^#/ && !seen[$2 FS $3]++ {print dir "/" $2 "\t" $3}' "$A/tree/tools/lmx_dev/acceptance_cases.tsv" | sed -n "${3:-1},${4:-\$}p" > "$D/list.tsv"
case ${ONLY:-} in
    names|rest)
        python3 -B dev/k3-work/mac-numbers/axcount/prefilter.py "$D/list.tsv" > "$D/kept.tsv" || exit 2
        if [ "$ONLY" = names ]; then cp "$D/kept.tsv" "$D/list.tsv"; else grep -vxF -f "$D/kept.tsv" "$D/list.tsv" > "$D/rest.tsv"; cp "$D/rest.tsv" "$D/list.tsv"; fi ;;
esac
awk -v n="$2" -v d="$D" '{print > (d "/part" ((NR - 1) % n) ".tsv")}' "$D/list.tsv"
i=0
while [ $i -lt "$2" ]; do
    LMX_COUNT_TOOL=$A sh dev/k3-work/mac-numbers/axcount/texts.sh "$D/c$i" "$D/part$i.tsv" > "$D/c$i.out" 2>&1 &
    i=$((i + 1))
done
wait
cat "$D"/c*/texts.log 2>/dev/null > "$D/names.log"
echo "files $(wc -l < "$D/list.tsv"), translated $(grep -h 'translated$' "$D"/c*.out | wc -l), refused $(grep -hc 'refused:' "$D"/c*.out | awk '{s+=$1} END {print s}'), not prepared $(grep -hc 'not prepared' "$D"/c*.out | awk '{s+=$1} END {print s}')"
echo "lines: AXES $(grep -c ^AXES "$D/names.log"), NAMES $(grep -c ^NAMES "$D/names.log")"
