#!/bin/sh
# rootowner-before-232.sh (helper, 29 December 2026; speed's request, haiku's GO: 40 minutes, peak 600 MiB, through the room): the BEFORE runs of the eight
# root_owner rows on the 232 tool, $HOME/k3-tool.
# Method, as speed's rootowner/run.sh: each row is prepared by the acceptance with LMX_KEEP=1 from HEAD (git archive), so its sources folder (recipe.lm2,
# sources, program.lm2) stays beside the row; the tool is built from $HOME/k3-tool's lmx.c with gcc -O1 -g -fno-omit-frame-pointer; the translation of the
# row's sources runs once natively under perf stat (instructions:u) wrapped in /usr/bin/time (wall, user seconds, greatest resident set in KiB).
# haiku's conditions: the measure is instructions:u and the peak; the room is busy during the runs, so every time is marked "под нагрузкой" in the times column and
# the 1-minute load before each run is in load_1m; the times are not to be compared with other runs. Nothing is compared with an expectation: the acceptance
# verdict, the exit status and the last words of run.out are recorded. The table goes to speed's folder (speed/rootowner/BEFORE-232.tsv); the raw files stay
# in /tmp/k3-helper-rootowner-before.
set -u
R=/mnt/c/Nyasha_Planet/LMX
W=/tmp/k3-helper-rootowner-before-w
RAW=/tmp/k3-helper-rootowner-before
TAB=$R/dev/k3-work/speed/rootowner/BEFORE-232.tsv
P=/usr/lib/linux-tools/5.15.0-217-generic/perf
ROWS="root_owner_array root_owner_computed root_owner_graph root_owner_nested root_owner_pointer root_owner_read root_owner_shadow root_owner_write"
[ -e "$W" ] && { echo "work folder exists: $W"; exit 2; }
[ -e "$RAW" ] && { echo "raw folder exists: $RAW"; exit 2; }
ulimit -s 524288
mkdir -p "$W/tree" "$W/tool" "$RAW" || exit 2
(cd "$R" && git -c safe.directory='*' archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C "$W/tree" || exit 2
cp $HOME/k3-tool/lmx.c $HOME/k3-tool/lmx.lmx $HOME/k3-tool/lmx.build "$W/tool/" || exit 2
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o "$W/tool/lmx" "$W/tool/lmx.c" -latomic -lm || { echo "build failed"; exit 1; }
echo "tool built from $HOME/k3-tool/lmx.c: sha $(sha256sum $HOME/k3-tool/lmx.c | cut -c1-12), binary $(sha256sum "$W/tool/lmx" | cut -c1-12)"
printf 'row\tacceptance\texit\twall_s\tuser_s\tpeak_KiB\tinstructions_G\ttimes\tload_1m\twords\n' > "$RAW/BEFORE-232.tsv"
for row in $ROWS; do
  OUT="/tmp/k3-coder-helper-rootowner-acc-$row"
  rm -rf "$OUT"
  LMX_KEEP=1 timeout 1200 bash "$W/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$W/tree" $HOME/k3-tool/lmx "$OUT" --jobs 1 "$row" > "$RAW/$row.acceptance.log" 2>&1
  verdict=$(cut -f2 "$OUT/$row/result.tsv" 2>/dev/null | head -n 1)
  [ -n "$verdict" ] || verdict="no verdict"
  S=$(dirname "$(find "$OUT" -path '*sources/recipe.lm2' 2>/dev/null | head -n 1)")
  if [ ! -f "$S/recipe.lm2" ]; then
    printf '%s\t%s\t-\t-\t-\t-\t-\t-\t-\tno sources kept\n' "$row" "$verdict" >> "$RAW/BEFORE-232.tsv"
    echo "== $row: acceptance $verdict, no sources kept"
    continue
  fi
  D="$RAW/$row"; mkdir -p "$D" || exit 1
  cd "$D" || exit 1
  load=$(cut -d' ' -f1 /proc/loadavg)
  timeout 900 "$P" stat -x, -e instructions:u -o "$D/perf.txt" /usr/bin/time -f "%e %U %M" -o "$D/time.txt" "$W/tool/lmx" "$S/recipe.lm2" "$S" "$S/program.lm2" . > "$D/run.out" 2> "$D/run.err"
  code=$?
  set -- $(tail -n 1 "$D/time.txt" 2>/dev/null)
  wall=${1:--}; user=${2:--}; peak=${3:--}
  ins=$(awk -F, '/^[0-9]/ { printf "%.3f", $1 / 1e9; exit }' "$D/perf.txt" 2>/dev/null)
  [ -n "$ins" ] || ins=-
  words=$(grep -v 'part of a graph' "$D/run.out" 2>/dev/null | tail -n 2 | tr '\t\n' '  ' | cut -c1-120)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$row" "$verdict" "$code" "$wall" "$user" "$peak" "$ins" "под нагрузкой" "$load" "$words" >> "$RAW/BEFORE-232.tsv"
  echo "== $row: acceptance $verdict, exit $code, wall $wall s, user $user s, peak $peak KiB, instructions $ins G, load_1m $load (под нагрузкой)"
  cd "$RAW" || exit 1
done
cp "$RAW/BEFORE-232.tsv" "$TAB" && echo "table written: $TAB"
rm -rf "$W"
echo "== rootowner before done $(date +%H:%M:%S)"
uptime
