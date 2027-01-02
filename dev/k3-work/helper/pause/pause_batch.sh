#!/bin/sh
# pause_batch.sh (helper, 2 January 2027; opus's check, first set): pause_row.sh over the rows that carry their own root line and run as they stand: common_types_letter,
# conv_add_row_letter, book_35_letter (letters, children, interpreted bodies), root_turns (root turns). Rows that need the acceptance launcher are not in this set yet.
# Done line: == pause batch done.
set -u
J=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pause
T=/tmp/k3-tree-opus-gn234/lmx-dev/kernel-3
sh "$J/pause_row.sh" common_types_letter "$T/tests/common_types_letter.lm2"
sh "$J/pause_row.sh" conv_add_row_letter "$T/tests/conv_add_row_letter.lm2"
sh "$J/pause_row.sh" book_35_letter "$T/tests/book_35_letter.lm2"
sh "$J/pause_row.sh" root_turns "$T/programs/root_turns.lm2"
echo "== pause batch done"
