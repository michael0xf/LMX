#!/bin/sh
# row6_reasons.sh (helper, 24 December 2026): prints the whole output of the gate's program for the six kernel files the mended
# run marked "row 6" (the table of that run keeps the first two lines only; the reason is the third). Run in the VM through room_wsl.sh.
OUT=/tmp/k3-helper-daily-gate/out-mended
SRC=/tmp/k3-helper-daily-gate/tree/src
for f in kernel/graph/printer.lm2 kernel/interpreter/interpreter.lm2 kernel/interpreter/interpreter_numbers.lm2 kernel/parser/numbers.lm2 kernel/translator/catalogue.lm2 kernel/translator/walk.lm2; do
    echo "== $f"
    LMX_GATE_FILE="$SRC/$f" LMX_GATE_BANNED=/tmp/k3-helper-daily-gate/tree/tools/lmx_dev/form_gate/BANNED.txt timeout 60 "$OUT/gate/product/lmx"
    echo "rc=$?"
done
