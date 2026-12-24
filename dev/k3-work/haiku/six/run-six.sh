#!/bin/sh
# run-six.sh (haiku, 24 December 2026): fifth's check of fable_pc's five edits (the sixth is only listed). On the base tree f15eab394 with the
# five edits laid over a copy of it: (1) the generations of the edited kernel; (2) the 63 named rows (thread, post_, mail, exchange, interpreter,
# callback, walk_check, physical) by the edited translator (product 2); (3) the same 63 rows by today's translator (the shared tool, COMMIT
# f15eab394) on the unedited base tree. Nothing of the common tree is changed; the folders are new under /tmp.
set -u
B=/tmp/k3-haiku-tree-f15eab394
E=/tmp/k3-haiku-tree-six-edit
G=/tmp/k3-haiku-gen-six
MY=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/lmx-dev/kernel-3
T=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/six/named63.tsv
test -d "$B" || { echo "no base tree $B"; exit 2; }
test ! -e "$E" || { echo "edited tree exists: $E"; exit 3; }
test ! -e "$G" || { echo "generations folder exists: $G"; exit 3; }
cp -a "$B" "$E" || exit 4
for f in calls thread exchange executor settle stub layout; do cp "$MY/kernel/$f.lm2" "$E/lmx-dev/kernel-3/kernel/$f.lm2" || exit 5; done
for f in exchange_loop executor_mail running turn_lent turn_lent_ground turn_lent_root; do cp "$MY/tests/$f.lm2" "$E/lmx-dev/kernel-3/tests/$f.lm2" || exit 5; done
printf 'base=f15eab394\noverlay=fable_pc five edits (haiku, 24 December): kernel calls, thread, exchange, executor, settle, stub, layout; tests exchange_loop, executor_mail, running, turn_lent, turn_lent_ground, turn_lent_root\n' > "$E/.k3-work"
echo "edited tree ready: kernel $(ls "$E/lmx-dev/kernel-3/kernel" | wc -l) files"
LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx LMX_GENERATIONS_BOUND=1800 sh "$E/tools/lmx_dev/generations_wsl.sh" "$E" "$G" > "$G.log" 2>&1
echo "generations exit $?"
grep -E "GENERATIONS|differs|product [123]" "$G.log" | tail -n 8 | cut -c1-180
test -x "$G/b/3/lmx" || { echo "no product 2 at b/3"; exit 6; }
bash "$E/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$E" "$G/b/3/lmx" /tmp/k3-coder-haiku-six-edit --jobs 4 --table "$T" > /tmp/k3-coder-haiku-six-edit.log 2>&1
echo "edited-translator run exit $?"
grep -E "===" /tmp/k3-coder-haiku-six-edit.log | tail -n 2 | cut -c1-200
bash "$B/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$B" /home/mtk/k3-tool/lmx /tmp/k3-coder-haiku-six-base --jobs 4 --table "$T" > /tmp/k3-coder-haiku-six-base.log 2>&1
echo "today's-translator run exit $?"
grep -E "===" /tmp/k3-coder-haiku-six-base.log | tail -n 2 | cut -c1-200
