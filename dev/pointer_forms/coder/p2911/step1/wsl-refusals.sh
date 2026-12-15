#!/bin/bash
# coder, 5 Dec 2026. The refusals of the registry unit (step 1) with the scratch frontend built by wsl-scratch-fe.sh.
# Expectations are from the rule (design/l1-to-l2, K33-K36), written before this run: a refusal is said with its
# place, the process answers nonzero, and no header twin and no output is published.
SRC=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-17
TAG=opus-linux-s5-17
W=/opt/apps/LMX/build2/coder-probes/regstage
S=$W/S
P=/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/coder/p2911/step1/probe_units
FE=$S/$TAG-feh01/l2trans.exe
O=$W/refusals
rm -rf "$O"
mkdir -p "$O"
cp "$P"/refusals/*.lm2 "$O/"
cd "$S/src" || exit 2
run () {  # NAME MODE(registry|program|header-only) UNIT
  local n=$1 mode=$2 u=$3
  rm -f "$O/$n.h.lm1" "$O/$n.out.lm1"
  if [ "$mode" = registry ]; then
    "$FE" 0 entry 0 -- --library --header "$O/$n.h.lm1" "$u" "$O/$n.out.lm1" > "$O/$n.log" 2>&1
  elif [ "$mode" = program ]; then
    "$FE" 0 entry 0 -- "$u" "$O/$n.out.lm1" > "$O/$n.log" 2>&1
  else
    "$FE" 0 entry 0 -- --header "$O/$n.h.lm1" "$u" "$O/$n.out.lm1" > "$O/$n.log" 2>&1
  fi
  local rc=$?
  local twin=no out=no
  [ -e "$O/$n.h.lm1" ] && twin=YES
  [ -e "$O/$n.out.lm1" ] && out=YES
  echo "== $n: rc=$rc twin=$twin out=$out"
  grep -a "l2trans" "$O/$n.log" | head -n 3 | cut -c1-330
}
run r1_statement registry "$O/r1_statement.lm2"
run r2_fn_body registry "$O/r2_fn_body.lm2"
run r3_define registry "$O/r3_define.lm2"
run r4_outside program "$O/r4_outside.lm2"
run r5_header_without_library header-only "$P/lmx_arena_blocks_abi.lm2"
run r6_unknown registry "$O/r6_unknown.lm2"
run r7_not_asked registry "$O/r7_not_asked.lm2"
run r8_argument registry "$O/r8_argument.lm2"
