#!/bin/sh
# wwm-bisect.sh (helper, 29 December 2026; coder's request, urgent, by opus's order): which change between the green ef6018db9 and the red 05b15353c makes
# the cursor check of tool 232 refuse (exit 15). The changed files of docs/com.mtk.map/src between the pins are six, all modified (status M, checked):
# bytes.lmx, collections.lmx, cursor.lmx, io.lmx, native/pages.lm2, storage.lmx.
# Steps: the red control (the red tree as it is); the six files from the green over the red, all at once; if that is green, halves of the six (each half from
# the green over the red); when both halves are red, the pair by greedy removal over the set; at the end one run on the current origin/main after git fetch.
# A tree is docs/com.mtk.map and tools/lmx_dev of a commit (git archive) with the chosen files put in from the green. The check is green when it exits 0 and
# prints "Mix owner, pages and cursors OK". Work is in /tmp/k3-helper-wwm; the summary is dev/k3-work/helper/wwm/wwm-summary.txt (every line is one run).
set -u
R=/mnt/c/Nyasha_Planet/LMX
W=/tmp/k3-helper-wwm
OUTD=$R/dev/k3-work/helper/wwm
GREEN=ef6018db9
RED=05b15353c
TOOL=/tmp/k3-opus-svc232/tool/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export CC="$TCC -B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc" ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
gx() { (cd "$R" && git -c safe.directory='*' "$@"); }
[ -x "$TOOL" ] || { echo "no tool $TOOL"; exit 2; }
[ -e "$W" ] && { echo "work folder exists: $W"; exit 2; }
mkdir -p "$W" "$OUTD" || exit 2
SUM="$OUTD/wwm-summary.txt"
: > "$SUM"
gx diff --name-status "$GREEN" "$RED" -- docs/com.mtk.map/src > "$W/status.txt" || exit 2
if grep -v '^M' "$W/status.txt" | grep -q .; then
  echo "added or deleted files in src, not handled here: $(tr '\n' ' ' < "$W/status.txt")" | tee -a "$SUM"
  exit 3
fi
CH=$(awk '$1=="M"{print $2}' "$W/status.txt" | tr '\n' ' ')
echo "changed src files, green -> red: $CH" | tee -a "$SUM"
K=0

# test_tree NAME COMMIT [FILE...]: a tree of COMMIT with the FILES put in from the green; prints the verdict; returns 0 when green
test_tree() {
  name=$1; commit=$2; shift 2
  files="$*"
  t="$W/tree-$name"
  rm -rf "$t"; mkdir -p "$t" || return 2
  gx archive "$commit" docs/com.mtk.map tools/lmx_dev | tar -x -C "$t" || return 2
  for f in "$@"; do
    mkdir -p "$t/$(dirname "$f")" || return 2
    gx show "$GREEN:$f" > "$t/$f" || return 2
  done
  rm -rf "$W/out-$name"
  ( cd "$t" && ulimit -v $((1212*1024)) && timeout 900 sh docs/com.mtk.map/http/shared/check_cursor.sh "$TOOL" "$W/out-$name" ) > "$W/$name.log" 2>&1
  code=$?
  last=$(grep -a -v '^[[:space:]]*$' "$W/$name.log" | tail -n 1 | cut -c1-200)
  if [ "$code" = 0 ] && grep -a -q 'Mix owner, pages and cursors OK' "$W/$name.log"; then res=GREEN; rc=0; else res=RED; rc=1; fi
  echo "$name: $res (exit $code); swapped in from green: ${files:-none}; last line: $last" | tee -a "$SUM"
  return $rc
}

# 1. the red control, as it is
test_tree red "$RED"

# 2. the six files from the green over the red, all at once
if test_tree all "$RED" $CH; then
  # 3. halves: each half from the green over the red, the smaller one kept while it stays green
  S="$CH"
  while [ "$(echo $S | wc -w)" -gt 1 ]; do
    n=$(echo $S | wc -w)
    h=$(( (n + 1) / 2 ))
    A=$(echo $S | tr ' ' '\n' | head -n $h | tr '\n' ' ')
    B=$(echo $S | tr ' ' '\n' | tail -n +$((h + 1)) | tr '\n' ' ')
    K=$((K + 1))
    if test_tree "a$K" "$RED" $A; then
      S="$A"
    else
      K=$((K + 1))
      if test_tree "b$K" "$RED" $B; then
        S="$B"
      else
        echo "both halves of [$S] are red: the pair is looked for by removal" | tee -a "$SUM"
        break
      fi
    fi
  done
  # 4. the pair (or more) by greedy removal: a file stays out when the rest without it is still green
  if [ "$(echo $S | wc -w)" -gt 1 ]; then
    T="$S"
    for f in $S; do
      rest=$(for g in $T; do [ "$g" = "$f" ] || echo "$g"; done | tr '\n' ' ')
      K=$((K + 1))
      if test_tree "m$K" "$RED" $rest; then
        T="$rest"
        echo "  $f is not needed: the rest is green" | tee -a "$SUM"
      else
        echo "  $f is needed: without it the rest is red" | tee -a "$SUM"
      fi
    done
    S="$T"
  fi
  echo "SWAPPED FROM GREEN INTO RED, the minimal set that turns the check green: $S" | tee -a "$SUM"
else
  echo "the six files from the green over the red: still RED, so the difference is outside them" | tee -a "$SUM"
  test_tree green "$GREEN"
  echo "other changed files in docs/com.mtk.map and tools/lmx_dev (green -> red), for the next search:" | tee -a "$SUM"
  gx diff --name-only "$GREEN" "$RED" -- docs/com.mtk.map tools/lmx_dev | tee -a "$SUM"
fi

# 5. the current origin/main after git fetch
gx fetch origin main > "$W/fetch.log" 2>&1
echo "git fetch origin main: exit $?" | tee -a "$SUM"
echo "current origin/main: $(gx rev-parse --short origin/main)" | tee -a "$SUM"
test_tree main origin/main
echo "== wwm bisect done $(date +%H:%M:%S)" | tee -a "$SUM"
