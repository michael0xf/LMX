#!/bin/sh
# j941.sh (haiku, 27 December 2026): seed 941 of the j-road run over main (nocode=2) again, with its folder kept (FUZZ_KEEP=1), so that the
# words of its first NOCODE can be read in j.raw. The translator and the fuzz tools are those of main_jtest.sh (/tmp/k3-j). Run in the room.
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
J=/tmp/k3-j
FZ=$REPO/dev/k3-work/cloud-fable-1/fuzz
P2=$J/gens/b/3/lmx
rm -rf "$J/one941"; mkdir -p "$J/one941" || exit 2
cd "$FZ" || exit 2
TOOL=$P2 FUZZ_REPO=$REPO FUZZ_BUILD=$J/fuzz FUZZ_AVOID=192 FUZZ_KEEP=1 sh "$FZ/one.sh" 941 2 "$J/one941" > "$J/one941.log" 2>&1
echo "one.sh exit $?: $(cat "$J/one941/941/verdict" 2>/dev/null | cut -c1-200)"
echo "NOCODE lines in j.raw: $(grep -c ' NOCODE ' "$J/one941/941/j.raw" 2>/dev/null)"
grep ' NOCODE ' "$J/one941/941/j.raw" 2>/dev/null | head -n 4 | cut -c1-300
echo "first lines of j.raw: $(head -n 3 "$J/one941/941/j.raw" 2>/dev/null | cut -c1-200 | tr '\n' '|')"
echo "j.err (first lines): $(head -n 3 "$J/one941/941/j.err" 2>/dev/null | cut -c1-200 | tr '\n' '|')"
echo "j941 done $(date '+%H:%M:%S')"
