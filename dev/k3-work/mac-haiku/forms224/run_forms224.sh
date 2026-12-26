#!/bin/sh
# run_forms224.sh (mac-haiku, 26 December 2026): the programs of the forms queue (mac-finder's lists, books-222) on the 224 base, both roads:
# the translator by Probe\run and the interpreter by the letter twin (the books' own LETTER driver, make_twin.py). One memory-window job.
set -u
F=dev/k3-work/mac-haiku/forms224
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
MK=dev/k3-work/mac-haiku/catch-223/proof/make_twin.py
K=build/mac-haiku/k224-from-mac-opus
T=build/mac-haiku/join224-full/base-gen/b/3/lmx
O=build/mac-haiku/forms224
mkdir -p $O $F/twins
tidy() { find "$1" -mindepth 1 ! -name program.out -delete 2>/dev/null; find "$1" -mindepth 1 -type d -empty -delete 2>/dev/null; }
while read -r P; do
  N=$(echo "$P" | sed 's#dev/k3-work/astra-web/books/##; s#/#_#; s#\.lm2$##')
  python3 -B "$RUN" "$K" "$T" "$P" 'Probe\run' "$O/tr-$N" < /dev/null > "$O/tr-$N.log" 2>&1; tidy "$O/tr-$N"
  python3 -B "$MK" "$P" "$F/twins/$N"_interp.lm2 > /dev/null 2>&1
  python3 -B "$RUN" "$K" "$T" "$F/twins/$N"_interp.lm2 - "$O/in-$N" < /dev/null > "$O/in-$N.log" 2>&1; tidy "$O/in-$N"
done < $F/programs.txt
echo "done: $O"
