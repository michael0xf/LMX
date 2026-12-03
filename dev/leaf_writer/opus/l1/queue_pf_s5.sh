#!/bin/bash
# bash queue_pf_s5.sh PREV NEXT [--quick REFERENCE_FULL_LABEL]: start NEXT after PREV's selected checks.
# The overlay of NEXT is taken from HEAD at that moment: whatever is pushed to s5 before PREV's set ends goes in.
# Opus, 2 Dec 2026 (moved here from the session scratchpad for the handoff, from_opus.md).
if [[ $# -ne 2 ]] && [[ $# -ne 4 || ${3:-} != --quick ]]; then
  echo "usage: bash queue_pf_s5.sh PREV NEXT [--quick REFERENCE_FULL_LABEL]" >&2; exit 2
fi
prev=$1; shift
for label in "$prev" "$1" "${3:-$prev}"; do [[ $label =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || exit 2; done
root=C:/Nyasha_Planet/LMX
out=$root/build2/opus-lw
parts=$out/chain-$prev-parts.out
head=$out/head-$prev
logs=("$out/$prev-build.out" "$out/$prev-overlay.out" "$out/$prev-selftests.out" "$parts")
failed="^(LW-(STOPPED|REFUSED)|QUICK-REFUSED|(ARCHIVE|OVERLAY|DEDENT) FAILED|kernel self-tests: exit [1-9][0-9]*|SELFTESTS-REFUSED|$prev-part[1-4] rc [1-9][0-9]* )"
while true; do
  if [[ -f $head/full.status ]]; then
    read -r rc < "$head/full.status"
    rc=${rc%$'\r'}
    case "$rc" in
      0) break ;;
      running) ;;
      *) echo "previous full build $prev exited $rc" >&2; exit 3 ;;
    esac
  else
    if [[ -f $head/quick.exit ]]; then
      read -r rc < "$head/quick.exit"
      rc=${rc%$'\r'}
      [[ $rc == 0 ]] || { echo "previous quick build $prev exited $rc" >&2; exit 3; }
      [[ -f $parts ]] || break
    fi
    # Full runs from before full.status and standalone wide runs have phase logs.
    for log in "${logs[@]}"; do
      [[ -f $log ]] || continue
      if reason=$(grep -E -m 1 "$failed" "$log"); then
        printf 'previous run %s failed (%s)\n%s\n' "$prev" "$log" "$reason" >&2
        exit 3
      fi
    done
    if [[ -f $parts ]] && grep -Eq "^$prev chain done " "$parts"; then break; fi
  fi
  sleep 2
done
exec bash "$root/dev/leaf_writer/opus/l1/start_pf_s5.sh" "$@"
