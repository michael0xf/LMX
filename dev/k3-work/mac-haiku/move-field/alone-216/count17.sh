#!/bin/sh
# count17.sh: the 17 moveField cases of kernel 216 through the interpreter, one line per case (mac-haiku, 25 December 2026).
# Each line is the case's RESULT line, or what stopped it: the number `methods left to the interpreter` is the count to read;
# 0 means the interpreter checked nothing.
M=/Users/mtk0xf/nyahska_planet/git/LMX/dev/k3-work/mac-haiku/move-field/alone-216
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17; do
  sh "$M/alone216.sh" "move_field_$n" 120
done
