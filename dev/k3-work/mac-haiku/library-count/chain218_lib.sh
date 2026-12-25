#!/bin/sh
# The library count over kernel 218 as it stands, from the repository root (sh dev/k3-work/mac-haiku/library-count/chain218_lib.sh).
# 1. kernel-3 at 218 without the array-count patch (a copy of build/mac-haiku/array-count/clean218, from git archive 05ae3c39d2);
# 2. its generations from the first-generation tool built from the 218 seed (build/mac-haiku/tool218/lmx): product 2 is the tool that stands;
# 3. the 46 single-file packages of docs/spec/patterns/LMX_Fn_Receivers/src translated by product 2 (run_library.py), one by one,
#    in one memory window.
# Status and logs: build/mac-haiku/library-count/chain218/. Run it after the array-count chain (dev/k3-work/mac-haiku/array-count/
# chain218_gen.sh) has finished, so that the two do not wait for the memory window together.
L=build/mac-haiku/library-count
C=$L/chain218
W="python3 -B dev/k3-work/texts/window/window.py run"
mkdir -p "$C"
cp -R build/mac-haiku/array-count/clean218/lmx-dev/kernel-3 "$L/k218" || exit 1

$W --jobs 1 --minutes 20 --mib 400 "mac-haiku: library count on kernel 218 (unpatched): generations" -- python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py build/mac-haiku/tool218/lmx "$L/k218" "$L/gen218" > "$C/gen.log" 2>&1
echo "generations exit $?" > "$C/status"
if ! grep -q "=== GENERATIONS EQUAL" "$C/gen.log"; then
  echo "generations not equal: no library run" >> "$C/status"
  exit 1
fi

$W --jobs 1 --minutes 60 --mib 400 "mac-haiku: library count on kernel 218: 46 single-file packages" -- env TOOL="$L/gen218/b/3/lmx" KERNEL="$L/k218" python3 -B dev/k3-work/mac-haiku/library-count/run_library.py r218 > "$C/run.log" 2>&1
echo "library run exit $?" >> "$C/status"
echo "chain done" >> "$C/status"
