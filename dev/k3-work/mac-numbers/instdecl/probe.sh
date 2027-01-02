#!/bin/sh
# probe.sh GEN OUT [PROGDIR]: the programs of make.py by a tool (GEN: a folder with 3/lmx and sources/, as mac_generations.sh makes it; it is
# copied, not changed). OUT under build/mac-numbers/, must not exist; from the root, through window.py. Prints each row's result and the first
# line of what it said.
set -e
ROOT=$PWD
GEN=$(cd "$1" && pwd)
mkdir -p "$(dirname "$2")"
mkdir "$2"
D=$(cd "$2" && pwd)
mkdir -p "$D/gen" "$D/tree" "$D/vendor" "$D/prog"
git archive HEAD lmx-dev/libraries third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree"
cp -R "$GEN/3" "$D/gen/3"
cp -R "$GEN/sources" "$D/gen/sources"
if [ -n "${3:-}" ]; then cp "$3"/tests/*.lm2 "$D/gen/sources/tests/"; cp "$3/ACCEPTANCE-ROWS.tsv" "$D/rows.tsv"
else python3 -B "$ROOT/dev/k3-work/mac-numbers/instdecl/make.py" "$D/prog"; cp "$D"/prog/tests/*.lm2 "$D/gen/sources/tests/"; cp "$D/prog/ACCEPTANCE-ROWS.tsv" "$D/rows.tsv"; fi
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$D/tree/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
LMX_PACKAGES=$D/tree/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old LMX_KEEP=1 sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/out" --table "$D/rows.tsv" --jobs "${JOBS:-1}" > "$D/acc.log" 2>&1 || true
while IFS="$(printf '\t')" read -r name file entry want note; do
  c=$D/out/$name
  said=$(cat "$c/tool.out" "$c/run.out" "$c/run.err" 2>/dev/null | grep -v 'bytes taken\|is walked\|another kernel\|kernel of the graph\|^warning\|^$' | grep -m1 'not made\|Structure\|refus\|error\|stops\|interpreted\|written' | cut -c1-170)
  res=$(grep "^$name " "$D/acc.log" | sed 's/^[^|]*| //' | cut -c1-60)
  printf '%-26s %-6s %-62s %s\n' "$name" "$note" "$res" "$said"
done < "$D/rows.tsv"
