#!/bin/sh
# probe_batch.sh (helper, 2 January 2027; opus's control first): probe_row.sh over the control rows (turn_idle_drop, turn_lent, turn_lent_root) and over
# common_types_letter as it is in the newer tree /tmp/k3-tree-opus-hn234 (copied into the kernel copy, run with entry AcceptanceLaunch\start).
# Done line: == probe batch done.
set -u
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pause
K=/tmp/k3-helper-ctl/kernel-3
sh "$J/probe_row.sh" turn_idle_drop "$K/tests/turn_idle_drop.lm2" 'Test\run'
sh "$J/probe_row.sh" turn_lent "$K/tests/turn_lent.lm2" 'TurnLentCheck\run'
sh "$J/probe_row.sh" turn_lent_root "$K/tests/turn_lent_root.lm2" 'AcceptanceLaunch\start'
sh "$J/probe_row.sh" common_types_letter_hn "$K/tests/common_types_letter.lm2" 'AcceptanceLaunch\start'
echo "== probe batch done"
