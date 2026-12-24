#!/bin/sh
# run-six-var.sh (haiku, 24 December 2026): a variant of fable_pc's five edits for fifth's check, in a COPY of the edited tree: the field
# exchange of the layout declared without @ (`exchange :Exchange_Turned`, a value of the function TYPE, not a pointer to it). Then the generations,
# the 63 named rows by product 2 of the variant, and the 63 named rows by today's translator on the unedited base tree. New folders under /tmp only.
set -u
B=/tmp/k3-haiku-tree-f15eab394
E=/tmp/k3-haiku-tree-six-edit
V=/tmp/k3-haiku-tree-six-var
G=/tmp/k3-haiku-gen-six-var
T=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/six/named63.tsv
test -d "$B" && test -d "$E" || { echo "a tree is missing"; exit 2; }
test ! -e "$V" || { echo "variant tree exists: $V"; exit 3; }
test ! -e "$G" || { echo "generations folder exists: $G"; exit 3; }
cp -a "$E" "$V" || exit 4
sed -i 's/^            exchange :@Exchange_Turned$/            exchange :Exchange_Turned/' "$V/lmx-dev/kernel-3/kernel/layout.lm2" || exit 5
echo "field lines changed: $(grep -c '^            exchange :Exchange_Turned$' "$V/lmx-dev/kernel-3/kernel/layout.lm2")"
printf 'base=f15eab394\noverlay=VARIANT of fable_pc five edits (haiku, 24 December): the layout field exchange without @\n' > "$V/.k3-work"
LMX_GENERATIONS_FROM_BINARY=/home/mtk/k3-tool/lmx LMX_GENERATIONS_BOUND=1800 sh "$V/tools/lmx_dev/generations_wsl.sh" "$V" "$G" > "$G.log" 2>&1
echo "generations exit $?"
grep -E "GENERATIONS|differs|built by TinyCC|not built|error:" "$G.log" | tail -n 12 | cut -c1-200
if [ -x "$G/b/3/lmx" ]; then
  bash "$V/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$V" "$G/b/3/lmx" /tmp/k3-coder-haiku-six-var --jobs 4 --table "$T" > /tmp/k3-coder-haiku-six-var.log 2>&1
  echo "variant run exit $?"
  grep "===" /tmp/k3-coder-haiku-six-var.log | tail -n 2 | cut -c1-200
else
  echo "no product 2 for the variant"
fi
bash "$B/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$B" /home/mtk/k3-tool/lmx /tmp/k3-coder-haiku-six-base --jobs 4 --table "$T" > /tmp/k3-coder-haiku-six-base.log 2>&1
echo "today's-translator run exit $?"
grep "===" /tmp/k3-coder-haiku-six-base.log | tail -n 2 | cut -c1-200
