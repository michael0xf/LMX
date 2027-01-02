#!/bin/sh
# arena_batch.sh (helper, 2 January 2027; opus's arena check): probe_arena.sh over the rows opus named (executor_mail, turn_idle_drop), the lent-turn rows
# (turn_lent, turn_lent_root: where two arenas could meet), and common_types_letter as it is in the newer tree hn234 (copied into the kernel copy, run with
# entry AcceptanceLaunch\start). Done line: == arena batch done.
set -u
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pause
K=/tmp/k3-helper-ctl/kernel-3
sh "$J/probe_arena.sh" executor_mail "$K/tests/executor_mail.lm2" 'ExecutorMailCheck\run'
sh "$J/probe_arena.sh" turn_idle_drop "$K/tests/turn_idle_drop.lm2" 'Test\run'
sh "$J/probe_arena.sh" turn_lent "$K/tests/turn_lent.lm2" 'TurnLentCheck\run'
sh "$J/probe_arena.sh" turn_lent_root "$K/tests/turn_lent_root.lm2" 'AcceptanceLaunch\start'
sh "$J/probe_arena.sh" common_types_letter_hn "$K/tests/common_types_letter.lm2" 'AcceptanceLaunch\start'
echo "== arena batch done"
