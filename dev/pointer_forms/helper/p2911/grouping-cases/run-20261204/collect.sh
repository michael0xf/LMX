#!/bin/bash
set -u
W=/home/mtk/grouping-cases
cd "$W/check" || exit 1
{
echo "name	mode	observable"
for n in prec_subtract prec_shift_add prec_lt_eq prec_bit_eq prec_xor_and prec_or_xor prec_or_and; do
  for m in interp native forced; do
    if [ "$m" = interp ]; then L="$n/interp.log"; else L="$n/$m/run.log"; fi
    v=$(grep -m1 "int: value" "$L" | grep -A0 "value" | head -1)
    a=$(grep -m1 -E "run answered|build answered|emit answered" "$L")
    t=$(grep -m1 "Trial: (run" "$L" | head -1)
    echo -e "$n\t$m\t${a:-ok} | $v | $t"
  done
done
for m in interp native forced; do
  if [ "$m" = interp ]; then L=index_call/interp.log; else L=index_call/$m/run.log; fi
  a=$(grep -m1 -E "run answered|stopped" "$L")
  echo -e "index_call\t$m\t$a | $(grep -m1 'int: value' $L) | $(grep -m1 'int: calls' $L) | $(grep -m1 'Trial: (run' $L)"
done
for n in incomplete_indep incomplete_numuse; do
  for m in interp native forced; do
    if [ "$m" = interp ]; then L="$n/interp.log"; else L="$n/$m/emit.log"; fi
    a=$(grep -m1 -E "build answered|emit answered" "$L")
    echo -e "$n\t$m\t$a"
  done
done
for n in sys_probe sys_pointer_probe; do
  for m in interp native forced; do
    if [ "$m" = interp ]; then L="$n/interp.log"; else L="$n/$m/run.log"; fi
    echo -e "$n\t$m\t$(grep -m1 'int: seen' $L) | $(grep -m1 'int: marker' $L) | $(grep -m1 'int: entered' $L) | $(grep -m1 -E 'answered|stopped' $L)"
  done
done
for n in sys_trial sys_pointer_trial; do
  for m in interp native forced; do
    if [ "$m" = interp ]; then L="$n/interp.log"; else L="$n/$m/run.log"; fi
    echo -e "$n\t$m\t$(grep -m1 -E 'answered|stopped' $L) | $(grep -m1 'int: after' $L) | $(grep -m1 'int: addressed' $L) | $(grep -m1 'int: marker' $L)"
  done
done
} > "$W/observables.tsv"
cat "$W/observables.tsv"
