#!/bin/sh
# seed-text.sh (haiku, 28 December 2026; the Android trial: the text of the kernel that seed/linux/lmx.c (commit 2f05ec90b) was made from). The tool 229
# translates the kernel-3 sources of that commit (git archive, unpacked here; the checkout is not touched) with the call the generations use: recipe,
# sources, tool-program, product folder. Its product gives the C (compared with the seed) and the text lmx.lmx of that kernel, which every binary of the
# seed needs beside it. Heavy: runs through the WSL room (room_wsl.sh) only.
J=/tmp/k3-coder-haiku-android
ARCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/android/seed-2f05.tar
S=$J/seedtree
P=$J/seedtext
TOOL=/tmp/k3-opus-tool229b/lmx
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool 229 with its text: $TOOL"; exit 2; }
test -f "$ARCH" || { echo "no archive $ARCH"; exit 2; }
rm -rf "$S" "$P"
mkdir -p "$S" "$P" || { echo "mkdir failed"; exit 2; }
tar xf "$ARCH" -C "$S" || { echo "unpack failed"; exit 2; }
K=$S/lmx-dev/kernel-3
test -f "$K/recipe.lm2" && test -f "$K/tool-program.lm2" || { echo "no recipe or tool-program in $K"; exit 2; }
echo "kernel files: $(ls "$K/kernel" | wc -l)"
cd "$P" || { echo "no cd"; exit 2; }
start=$(date +%s)
( ulimit -v $((1212 * 1024)) && exec timeout 1500 "$TOOL" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$P" > "$P/run.out" 2> "$P/run.err" < /dev/null )
rc=$?
echo "translate of the seed kernel by tool 229: exit $rc in $(( $(date +%s) - start )) s"
echo "product: $(ls "$P" | tr '\n' ' ')"
echo "text lmx.lmx: $(stat -c %s "$P/lmx.lmx" 2>/dev/null) bytes, sha1 $(sha1sum "$P/lmx.lmx" 2>/dev/null | cut -c1-16)"
echo "C lmx.c: $(stat -c %s "$P/lmx.c" 2>/dev/null) bytes, sha1 $(sha1sum "$P/lmx.c" 2>/dev/null | cut -c1-16); seed lmx.c sha1 $(sha1sum "$J/lmx.c" | cut -c1-16)"
echo "lines of the C that differ from the seed: $(diff "$J/lmx.c" "$P/lmx.c" 2>/dev/null | grep -c '^[<>]')"
diff "$J/lmx.c" "$P/lmx.c" 2>/dev/null | cut -c1-160 | head -n 4
echo "seed text of the previous Android copy (tool 229's own text): $(sha1sum "$J/lmx-android.lmx" 2>/dev/null | cut -c1-16)"
echo "seed text done $(date '+%H:%M:%S')"
