#!/bin/bash
set -u
W=/home/mtk/grouping-cases
cd "$W/check" || exit 1
after_log() { awk '/GRAPH-AFTER-BEGIN/{f=1;next}/GRAPH-AFTER-END/{f=0}f' "$1"; }
{
echo "name	mode	answer_or_stop	AFTER_value	AFTER_calls	AFTER_seen	AFTER_marker	AFTER_addressed	AFTER_after"
for n in prec_subtract prec_shift_add prec_lt_eq prec_bit_eq prec_xor_and prec_or_xor prec_or_and; do
  for m in interp native forced; do
    if [ "$m" = interp ]; then L="$n/interp.log"; else L="$n/$m/run.log"; fi
    A=$(after_log "$L")
    echo -e "$n\t$m\t$(grep -m1 -E 'answered|stopped' "$L" || echo ok)\t$(echo "$A" | grep -m1 'int: value')\t-\t-\t-\t-\t-"
  done
done
for m in interp native forced; do
  if [ "$m" = interp ]; then L=index_call/interp.log; else L=index_call/$m/run.log; fi
  A=$(after_log "$L")
  echo -e "index_call\t$m\t$(grep -m1 -E 'answered|stopped' "$L")\t$(echo "$A" | grep -m1 'int: value')\t$(echo "$A" | grep -m1 'int: calls')\t-\t-\t-\t-"
done
for n in sys_probe sys_pointer_probe; do
  for m in interp native forced; do
    if [ "$m" = interp ]; then L="$n/interp.log"; else L="$n/$m/run.log"; fi
    A=$(after_log "$L")
    echo -e "$n\t$m\tok\t-\t-\t$(echo "$A" | grep -m1 'int: seen')\t$(echo "$A" | grep -m1 'int: marker' | head -1)\t-\t-"
  done
done
for n in sys_trial sys_pointer_trial; do
  for m in interp native forced; do
    if [ "$m" = interp ]; then L="$n/interp.log"; else L="$n/$m/run.log"; fi
    A=$(after_log "$L")
    echo -e "$n\t$m\t$(grep -m1 -E 'answered|stopped' "$L")\t-\t-\t-\t$(echo "$A" | grep -m1 'int: marker' | head -1)\t$(echo "$A" | grep -m1 'int: addressed')\t$(echo "$A" | grep -m1 'int: after' | head -1)"
  done
done
} > "$W/observables.tsv"
cat "$W/observables.tsv"
