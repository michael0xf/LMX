#!/bin/sh
# programs.sh <run.sh output root, with 10/ 08/ zero/ check/> : one file per program that is right on all three roads (COUNT.tsv), in
# programs/, and its row for tools/lmx_dev/acceptance_cases.tsv in ACCEPTANCE-ROWS.tsv. The file is the example and its parts, unchanged
# (perl P19 with the call of fixes.tsv), then the wrapper `ZProbe:` as run.sh left it, with the handlers it added.
set -u
HERE=$(cd "$(dirname "$0")" && pwd); cd "$HERE" || exit 2
R=$1
mkdir -p programs; rm -f programs/*.lm2
printf '# case\ttest file\tentry\texpected exit\tnote\n' > ACCEPTANCE-ROWS.tsv
awk -F'\t' 'FNR>1 && ($8=="верно" || $8 ~ /в копии исправлен: верно/) {split($2,c," "); print c[1] "\t" $1 "\t" $3}' COUNT.tsv |
while IFS="$(printf '\t')" read -r id file expected; do
    d=
    for g in 10 08 zero check; do [ -d "$R/$g/$id/d/examples" ] && { d=$R/$g/$id/d/examples; break; }; done
    [ -n "$d" ] || { echo "no run of $id" >&2; continue; }
    n=cs2_$(printf '%s' "$id" | tr '-' '_')
    wrap=$(cat cases/*.tsv | awk -F'\t' -v id="$id" '$1==id && $2!="walk:" {print $2; exit}')
    {
        printf '# %s: %s\n' "$file" "$expected" | cut -c1-400
        k=1; while [ -f "$d/zex$k.lm2" ]; do cat "$d/zex$k.lm2"; printf '\n'; k=$((k+1)); done
        [ -s "$d/zlib.lm2" ] && cat "$d/zlib.lm2"
        cat "$d/zcheck.lm2"
    } > programs/$n.lm2
    note="$file"
    case $wrap in *.call.lm2) note="$note; the answer is not compared: a group, the wrapper has nothing to read it with" ;; esac
    case $(grep -c "^$file	" fixes.tsv 2>/dev/null) in 0) ;; *) note="$note; with the call of fixes.tsv" ;; esac
    printf '%s\t../programs/%s.lm2\tZProbe\\run\t0\t%s\n' "$n" "$n" "$note" >> ACCEPTANCE-ROWS.tsv
done
ls programs | wc -l
