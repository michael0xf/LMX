#!/bin/sh
# build_base230_s.sh (haiku, 28 December 2026; Sonnet's export of be5e0b91d, checked against the git blobs of that commit, then the words patch)
# The export is unpacked into a new folder; nothing is run from it. The blob list ls230.txt is git ls-tree of be5e0b91d (kernel-3 and tools).
set -u
SRC=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/k230.tar
LIST=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/s23/ls230.txt
T=/tmp/k3-haiku-base230-s/tree
rm -rf /tmp/k3-haiku-base230-s
mkdir -p "$T" || exit 2
tar -xf "$SRC" -C "$T" || exit 2
cp -r /tmp/k3-tree-opus-t229e/third_party "$T/" || exit 2
ok=0; bad=0; missing=0
while read -r mode type sha path; do
    f="$T/$path"
    if [ ! -f "$f" ]; then missing=$((missing + 1)); continue; fi
    got=$(git hash-object "$f")
    if [ "$got" = "$sha" ]; then ok=$((ok + 1)); else bad=$((bad + 1)); [ "$bad" -le 5 ] && echo "differs: $path"; fi
done < "$LIST"
echo "blobs of be5e0b91d: same $ok, differ $bad, missing $missing"
if [ "$bad" -ne 0 ] || [ "$missing" -ne 0 ]; then echo "not applied: the export is not the commit"; exit 3; fi
python3 -I -B /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/words/apply_words.py "$T"; echo "apply_words exit $?"
