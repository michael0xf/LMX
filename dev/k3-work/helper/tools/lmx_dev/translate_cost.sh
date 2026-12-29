#!/bin/sh
# translate_cost.sh TOOLFOLDER TREE [BASE.tsv] (helper, 29 December 2026; sonnet's judge of the price of a small translation, through opus).
# TOOLFOLDER: a generation folder with lmx.c, lmx.build and lmx.lmx (e.g. /tmp/k3-coder-fast-sonnett2b/generations/b/3). The tool is built from its lmx.c by
#   TinyCC with the flags of its lmx.build (the row from TREE/tools/lmx_dev/target_row.sh), as the judge tr.sh does; no patch is applied.
# TREE: a tree with tools/lmx_dev/target_row.sh.
# Measured, for each of two cases:
#   start:     the tool without arguments (its start); the program's exit status 2 is the usage path, not an error here;
#   translate: the 7-line program of tr.sh (recipe product lmx.c, checks empty) translated by the tool into out/lmx.c.
# Order (sonnet, 29 December 2026; corrected at 10:08 and again later the same day): the translation runs natively first (time, peak, C). Its callgrind run
# follows unless the native peak is red against BASE (more than 10 % above the base's) or the native cpu time is more than 5 times the base's; then the
# instructions are not measured ("-") and the row is RED with that note. A C other than the base's does not stop the callgrind run: it is marked CDIFF.
# RED is decided by the instructions and the peak only (sonnet, 10:08: under a load of 19 the cpu time and the wall time of a start with the same
# instructions turn red by mistake). The cpu time is shown and, as the one case above, decides a skip; the wall time is shown and decides nothing.
# Per case: instructions (the total of callgrind, cg.out), cpu seconds (user+system), wall seconds and peak resident set in KiB (/usr/bin/time %M, from a
# native run, the last line of the time file), and for translate: the size and sha256 of out/lmx.c.
# Prints TSV. With BASE.tsv (an earlier output of this script): a row is RED when its instructions or its peak is more than 10 % above the base's;
# a translated C that differs from the base's is marked CDIFF (a mark, not a refusal). Run through room_wsl_q.sh (ROOM_WHO=helper), one at a time.
set -u
TOOLFOLDER=${1:?usage: translate_cost.sh TOOLFOLDER TREE [BASE.tsv]}
TREE=${2:?TREE}
BASE=${3:-}
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
for f in lmx.c lmx.lmx lmx.build; do [ -f "$TOOLFOLDER/$f" ] || { echo "no $f in $TOOLFOLDER" >&2; exit 2; }; done
[ -f "$TREE/tools/lmx_dev/target_row.sh" ] || { echo "no target_row.sh in $TREE" >&2; exit 2; }
NAME=$(echo "$TOOLFOLDER" | tr '/' '_' | sed 's/^_//')
W=/tmp/k3-helper-tcost-$NAME
rm -rf "$W"
mkdir -p "$W/tool" "$W/src" "$W/start" "$W/out" "$W/out2" || exit 2

# the tool: built from its lmx.c by TinyCC, with the flags of its build row, beside its text
cp "$TOOLFOLDER/lmx.c" "$TOOLFOLDER/lmx.lmx" "$TOOLFOLDER/lmx.build" "$W/tool/" || exit 2
(
  cd "$TREE" || exit 2
  TAB=$(printf '\t'); HERE=$TREE/tools/lmx_dev; CHECKOUT=$TREE; export HERE CHECKOUT TAB ATOMIC
  . tools/lmx_dev/target_row.sh
  lmx_target "$W/tool/lmx.build" "$ATOMIC" || exit 2
  ( ulimit -v $((1212 * 1024)) && exec "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$W/tool/lmx" "$W/tool/lmx.c" $LIBS ) > "$W/tool/build.out" 2>&1
) || { echo "build row failed for $TREE" >&2; exit 2; }
[ -x "$W/tool/lmx" ] || { echo "TinyCC did not build the tool: $(tail -n 2 "$W/tool/build.out")" >&2; exit 2; }
TOOLSHA=$(sha256sum "$TOOLFOLDER/lmx.c" | cut -c1-16)
BINSHA=$(sha256sum "$W/tool/lmx" | cut -c1-16)

# the 7-line program and its recipe, as in dev/k3-work/sonnet/judge/tr.sh
printf 'Main:\n    return: int\n    run:\n        # the answer\n        n :int 40\n        text :@char "two"\n        return: n + 2\nMain\\run()\n' > "$W/src/program.lm2"
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$W/src/recipe.lm2"

# measures: a time file's last line is the rusage line (the first line can say the exit status)
timeline() { tail -n 1 "$1" 2>/dev/null; }

# start: the tool without arguments, native time and callgrind's total
cp "$W/tool/lmx" "$W/tool/lmx.lmx" "$W/tool/lmx.c" "$W/tool/lmx.build" "$W/start/" 2>/dev/null
( cd "$W/start" && ulimit -s 524288 && /usr/bin/time -f "%U %S %e %M" -o time.txt ./lmx > /dev/null 2>&1; valgrind --tool=callgrind --callgrind-out-file=cg.out ./lmx > /dev/null 2> vg.err )
S_INS=$(awk '/^totals:/ {print $2}' "$W/start/cg.out" 2>/dev/null)
read -r S_U S_S S_W S_M <<EOF
$(timeline "$W/start/time.txt")
EOF
S_CPU=$(awk -v u="${S_U:-0}" -v s="${S_S:-0}" 'BEGIN {printf "%.2f", u + s}')

# translate, native first: the time, the peak and the C of the translation
( cd "$W/out" && rm -f lmx.c && ulimit -s 524288 && /usr/bin/time -f "%U %S %e %M" -o time.txt "$W/tool/lmx" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" . > run.txt 2>&1; echo "$?" > code.txt )
T_CODE=$(cat "$W/out/code.txt" 2>/dev/null)
read -r T_U T_S T_W T_M <<EOF
$(timeline "$W/out/time.txt")
EOF
T_CPU=$(awk -v u="${T_U:-0}" -v s="${T_S:-0}" 'BEGIN {printf "%.2f", u + s}')
C_BYTES=0; C_SHA=none
if [ -f "$W/out/lmx.c" ]; then C_BYTES=$(wc -c < "$W/out/lmx.c"); C_SHA=$(sha256sum "$W/out/lmx.c" | cut -c1-16); fi
# against BASE: a red peak (more than 10 %) or a native cpu time more than 5 times the base's means no callgrind run (instructions "-"); a C other than
# the base's does not stop it (sonnet, 10:08, corrected later the same day)
T_PEAK_RED=0; T_CPU_5X=0
if [ -n "$BASE" ] && [ -f "$BASE" ]; then
  T_PEAK_RED=$(awk -F'\t' -v p="${T_M:-0}" '$1 == "translate" { if ($5 > 0 && p / $5 > 1.10) r = 1 } END { print r + 0 }' "$BASE")
  T_CPU_5X=$(awk -F'\t' -v c="$T_CPU" '$1 == "translate" { if ($3 > 0 && c / $3 > 5) r = 1 } END { print r + 0 }' "$BASE")
fi
if [ "$T_PEAK_RED" = 1 ] || [ "$T_CPU_5X" = 1 ]; then
  T_INS="-"
else
  ( cd "$W/out2" && rm -f lmx.c && ulimit -s 524288 && valgrind --tool=callgrind --callgrind-out-file=cg.out "$W/tool/lmx" "$W/src/recipe.lm2" "$W/src" "$W/src/program.lm2" . > vrun.txt 2> vg.err )
  T_INS=$(awk '/^totals:/ {print $2}' "$W/out2/cg.out" 2>/dev/null)
fi

# the TSV: one row per case; with a base, the ratios and the marks
{
  echo "# tool C sha256 ${TOOLSHA}, built binary sha256 ${BINSHA}, folder ${TOOLFOLDER}, tree ${TREE}, translate exit ${T_CODE:-?}"
  printf 'case\tinstructions\tcpu_s\twall_s\tpeak_KiB\tC_bytes\tC_sha256\tverdict\n'
  printf 'start\t%s\t%s\t%s\t%s\t-\t-\t' "${S_INS:-0}" "$S_CPU" "${S_W:-0}" "${S_M:-0}"
  echo "ok"
  printf 'translate\t%s\t%s\t%s\t%s\t%s\t%s\t' "${T_INS:-0}" "$T_CPU" "${T_W:-0}" "${T_M:-0}" "$C_BYTES" "$C_SHA"
  if [ "${T_CODE:-1}" = 0 ]; then echo "ok"; else echo "FAIL exit ${T_CODE:-?}"; fi
} > "$W/result.tsv"
if [ -n "$BASE" ] && [ -f "$BASE" ]; then
  awk -F'\t' -v OFS='\t' '
    FNR == NR { if ($0 ~ /^#/ || $0 ~ /^case/) next; bi[$1]=$2; bc[$1]=$3; bp[$1]=$5; bsha[$1]=$7; next }
    /^#/ { print; next }
    /^case/ { print "case", "instructions", "cpu_s", "wall_s", "peak_KiB", "C_bytes", "C_sha256", "verdict", "base_instr_ratio", "base_cpu_ratio", "base_peak_ratio", "C_vs_base"; next }
    {
      k=$1; ri="-"; rc="-"; rp="-"; mark="same"; red=0
      if ($2 != "-" && (k in bi) && bi[k] > 0) { ri=sprintf("%.3f", $2/bi[k]); if ($2/bi[k] > 1.10) red=1 }
      if ((k in bc) && bc[k] > 0) rc=sprintf("%.3f", $3/bc[k])
      if ((k in bp) && bp[k] > 0) { rp=sprintf("%.3f", $5/bp[k]); if ($5/bp[k] > 1.10) red=1 }
      if (k == "translate") { if ($7 != "none" && bsha[k] != "" && bsha[k] != $7) mark="CDIFF" } else mark="-"
      v=$8
      if (k == "translate" && $2 == "-") v="RED (instructions not taken: red peak or cpu over 5x base) " v
      else if (red) v="RED " v
      print $1, $2, $3, $4, $5, $6, $7, v, ri, rc, rp, mark
    }' "$BASE" "$W/result.tsv"
else
  cat "$W/result.tsv"
fi
