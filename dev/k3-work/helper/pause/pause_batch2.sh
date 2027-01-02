#!/bin/sh
# pause_batch2.sh (helper, 2 January 2027; opus's order: the first four, then these): pause_row2.sh (the preparation of the tree) over the rows of the acceptance
# table: first the four with a root line or a launcher (common_types_letter, conv_add_row_letter, book_35_letter, root_turns), then executor_*, post_*, keep_count.
# Done line: == pause batch2 done.
set -u
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pause
T=/tmp/k3-tree-opus-gn234/lmx-dev/kernel-3
sh "$J/pause_row2.sh" common_types_letter "$T/tests/common_types_letter.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" conv_add_row_letter "$T/tests/conv_add_row_letter.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" book_35_letter "$T/tests/book_35_letter.lm2" -
sh "$J/pause_row2.sh" root_turns "$T/programs/root_turns.lm2" -
sh "$J/pause_row2.sh" executor_mail "$T/tests/executor_mail.lm2" 'ExecutorMailCheck\run'
sh "$J/pause_row2.sh" executor_close_deferred "$T/tests/executor.lm2" 'ExecutorCheck\watchdog\run'
sh "$J/pause_row2.sh" post_form "$T/tests/post_form.lm2" 'PostForm\run'
sh "$J/pause_row2.sh" post_named "$T/tests/post_named.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" post_values "$T/tests/post_values.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" post_result "$T/tests/post_result.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" post_catch "$T/tests/post_catch.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" post_graphs "$T/tests/post_graphs.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" post_undelivered "$T/tests/post_undelivered.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" post_timeout "$T/tests/post_timeout.lm2" 'AcceptanceLaunch\start'
sh "$J/pause_row2.sh" keep_count "$T/tests/keep_count.lm2" 'AcceptanceLaunch\start'
echo "== pause batch2 done"
