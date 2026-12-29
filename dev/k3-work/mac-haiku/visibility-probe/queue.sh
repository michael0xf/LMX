#!/bin/sh
# visibility probe runs (mac-haiku, 29 December 2026): the two kernels one after another, the window keeps the memory
R=$(pwd)
V=dev/k3-work/mac-haiku/visibility-probe
for g in 232 233; do
  python3 -B "$R/dev/k3-work/texts/window/window.py" run --jobs 1 --minutes 60 --mib 300 "mac-haiku: visibility probe for fable_pc, both roads, kernel $g" -- \
    sh "$R/dev/k3-work/mac/mac_acceptance.sh" "$R/build/mac-haiku/visibility-probe/gen$g" "$R/build/mac-haiku/visibility-probe/run$g" --jobs 1 --table "$R/$V/cases.tsv"
  echo "kernel $g run exit: $?"
done
