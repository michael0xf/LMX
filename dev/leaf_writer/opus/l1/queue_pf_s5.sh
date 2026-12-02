#!/bin/bash
# bash queue_pf_s5.sh PREV NEXT [--quick REFERENCE_FULL_LABEL]: start NEXT after PREV's selected checks.
# The overlay of NEXT is taken from HEAD at that moment: whatever is pushed to s5 before PREV's set ends goes in.
# Opus, 2 Dec 2026 (moved here from the session scratchpad for the handoff, from_opus.md).
if [[ $# -ne 2 ]] && [[ $# -ne 4 || ${3:-} != --quick ]]; then
  echo "usage: bash queue_pf_s5.sh PREV NEXT [--quick REFERENCE_FULL_LABEL]" >&2; exit 2
fi
prev=$1; shift
for label in "$prev" "$1" "${3:-$prev}"; do [[ $label =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || exit 2; done
out=C:/Nyasha_Planet/LMX/build2/opus-lw
parts=$out/chain-$prev-parts.out
while true; do
  if [[ -f $parts ]]; then
    grep -Fq "$prev chain done " "$parts" && break
  elif [[ -f $out/head-$prev/quick.exit ]]; then
    read -r rc < "$out/head-$prev/quick.exit"
    [[ $rc == 0 ]] || { echo "previous quick build $prev exited $rc" >&2; exit 3; }
    break
  fi
  sleep 5
done
exec bash C:/Nyasha_Planet/LMX/dev/leaf_writer/opus/l1/start_pf_s5.sh "$@"
