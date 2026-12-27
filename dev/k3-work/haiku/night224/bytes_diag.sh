#!/bin/sh
# bytes_diag.sh (haiku, 27 December 2026): the first memory result of the night was BYTES: the self-translation under the MemorySanitizer build
# of the translator exited 0 with no report, but lmx.c and lmx.lmx differ from the seed (same sizes; lmx.build is the same).
# This keeps the outputs of two runs of the same self-translation, under the instrument's environment (LC_ALL=C, ASLR off):
# the MemorySanitizer translator of the night's memory section, and the plain tool of the night. Each is compared with the seed.
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
R=/tmp/k3-night224/root
SRC=$R/src
N=/tmp/k3-night224/nights/night-2026-12-27-011401
MSAN=$N/memory/translator/lmx
PLAIN=/tmp/k3-night224/tool/lmx
SEED=/tmp/k3-night224/tool
O=/tmp/k3-haiku-analysis/bytes
rm -rf "$O"; mkdir -p "$O/msan" "$O/plain" || exit 2
export LC_ALL=C LMX_CASE_WAY=short LMX_LIBRARIES=$R/third_party/lmx_c99_compact/vendor LMX_PACKAGES=$R/lmx-dev/libraries
export ASAN_OPTIONS='detect_leaks=0:quarantine_size_mb=8:thread_local_quarantine_size_kb=128:malloc_context_size=5' UBSAN_OPTIONS='print_stacktrace=1' MSAN_OPTIONS='halt_on_error=1:exit_code=86:print_stacktrace=1' TSAN_OPTIONS='halt_on_error=0:exitcode=87:history_size=2'
echo "start $(date '+%H:%M:%S')"
( cd "$O/plain" && setarch x86_64 -R "$PLAIN" "$SRC/tool/recipe.lm2" "$SRC/kernel" "$SRC/tool/tool-program.lm2" "$O/plain" > plain.out 2> plain.err ); echo "plain tool exit $? at $(date '+%H:%M:%S')"
( cd "$O/msan" && setarch x86_64 -R "$MSAN" "$SRC/tool/recipe.lm2" "$SRC/kernel" "$SRC/tool/tool-program.lm2" "$O/msan" > msan.out 2> msan.err ); echo "msan translator exit $? at $(date '+%H:%M:%S')"
for d in plain msan; do
    for f in lmx.c lmx.lmx lmx.build; do
        if cmp -s "$SEED/$f" "$O/$d/$f"; then
            echo "$d $f SAME as the seed"
        else
            echo "$d $f DIFFERS from the seed: $(cmp -l "$SEED/$f" "$O/$d/$f" | wc -l) bytes; first: $(cmp "$SEED/$f" "$O/$d/$f" 2>&1 | head -n 1)"
        fi
    done
done
echo "--- differing lines of lmx.c, msan against the seed (count, then the first 12):"
diff "$SEED/lmx.c" "$O/msan/lmx.c" | grep -c '^<'
diff "$SEED/lmx.c" "$O/msan/lmx.c" | head -n 12 | cut -c1-260
echo "--- differing lines of lmx.c, plain against the seed (count):"
diff "$SEED/lmx.c" "$O/plain/lmx.c" 2>/dev/null | grep -c '^<'
echo "--- msan stderr (first 6 lines):"
head -n 6 "$O/msan/msan.err" | cut -c1-240
echo "done $(date '+%H:%M:%S')"
