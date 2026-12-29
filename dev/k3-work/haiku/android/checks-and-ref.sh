#!/bin/sh
# checks-and-ref.sh (haiku, 28 December 2026; opus: the text of the seed beside each binary, the gcc -O1 reference, and the first check of each binary).
# 1. The text of the seed is seed/linux/lmx.lmx of origin/main: 6550898 bytes, sha1 f5ee321c36251275; the second line of the seed C names it
#    (/* text 6550898 666b3710d53a1478 ... */). A binary reads its text under its own name with the ending .lmx, in its own folder.
# 2. The reference of the same seed C (sha1 710f530070fa2e79) built by gcc -O1 with the switches of the Android compile, its text beside it: ref-gcc/lmx.
# 3. The first check: no arguments. The usage line and exit 2 are expected (the tool of 229 says so on Linux). Runs through the WSL room only.
J=/tmp/k3-coder-haiku-android
SCR=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/android
TXT=$SCR/seed-linux-lmx.lmx
test "$(sha1sum "$TXT" | cut -c1-16)" = f5ee321c36251275 || { echo "seed text sha1 differs"; exit 2; }
test "$(sha1sum "$J/lmx.c" | cut -c1-16)" = 710f530070fa2e79 || { echo "seed C sha1 differs in the job folder"; exit 2; }
cp "$TXT" "$J/lmx-android.lmx" || exit 2
cp "$TXT" "$J/x86_64/lmx-android-x86_64.lmx" || exit 2
cp "$TXT" "$J/qemu-tool/lmx.lmx" || exit 2
mkdir -p "$J/ref-gcc" || exit 2
cp "$J/lmx.c" "$J/ref-gcc/lmx.c" || exit 2
cp "$TXT" "$J/ref-gcc/lmx.lmx" || exit 2
cd "$J/ref-gcc" || exit 2
s=$(date +%s)
gcc -O1 -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -Wno-error=format-security -Wno-error=unused-result -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 lmx.c -o lmx -lm > build.err 2>&1 < /dev/null
rc=$?
echo "gcc -O1 reference: exit $rc in $(( $(date +%s) - s )) s; error lines $(grep -c 'error' build.err); warning lines $(grep -c 'warning:' build.err); binary $(stat -c %s lmx 2>/dev/null) bytes"
s=$(date +%s)
timeout 300 "$J/ref-gcc/lmx" > ref.check.out 2> ref.check.err < /dev/null
rc=$?
echo "no-argument check, gcc -O1 reference: exit $rc in $(( $(date +%s) - s )) s; stdout $(wc -c < ref.check.out) bytes; stderr $(wc -c < ref.check.err) bytes"
head -c 300 ref.check.out | tr -d '\r'
head -c 300 ref.check.err | tr -d '\r'
s=$(date +%s)
timeout 300 "$J/x86_64/lmx-android-x86_64" > "$J/x86_64/check.out" 2> "$J/x86_64/check.err" < /dev/null
rc=$?
echo "no-argument check, android x86_64 native: exit $rc in $(( $(date +%s) - s )) s; stdout $(wc -c < "$J/x86_64/check.out") bytes; stderr $(wc -c < "$J/x86_64/check.err") bytes"
head -c 300 "$J/x86_64/check.out" | tr -d '\r'
head -c 300 "$J/x86_64/check.err" | tr -d '\r'
s=$(date +%s)
timeout 600 /home/mtk/.local/opt/qemu/usr/bin/qemu-aarch64-static "$J/lmx-android" > "$J/qemu-check.out" 2> "$J/qemu-check.err" < /dev/null
rc=$?
echo "no-argument check, android under qemu: exit $rc in $(( $(date +%s) - s )) s; stdout $(wc -c < "$J/qemu-check.out") bytes; stderr $(wc -c < "$J/qemu-check.err") bytes"
head -c 300 "$J/qemu-check.out" | tr -d '\r'
head -c 300 "$J/qemu-check.err" | tr -d '\r'
echo "checks and reference done $(date '+%H:%M:%S')"
