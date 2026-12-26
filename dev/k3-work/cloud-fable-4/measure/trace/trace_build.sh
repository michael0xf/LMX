#!/bin/sh
# trace_build.sh TOOLDIR OUTDIR: the tool of TOOLDIR (lmx.c, lmx.lmx, lmx.build) built once more with the access hooks of trace_rt.c, into OUTDIR/lmx with the
# same lmx.c and lmx.lmx beside it. A MEASUREMENT ONLY: the C is the tool's own; two functions get a wrapper by their names (the arena's allocator and the maker of a
# record with storage), and the memory functions of libc are named by -D so that their reads are counted. The product of the traced tool is compared with the plain
# one by trace_run.sh.
set -u
FROM=${1:?}; OUT=${2:?}
HERE=$(cd "$(dirname "$0")" && pwd)
[ -f "$FROM/lmx.c" ] && [ -f "$FROM/lmx.lmx" ] || { echo "no lmx.c and lmx.lmx in $FROM"; exit 2; }
mkdir -p "$OUT" || exit 2
awk '
    /^static unsigned char \* l_Arena_arena_count_alignment_owner_behind_[0-9a-f]+\(KernelArena \* arena, size_t count, size_t alignment, KernelLmx \* owner, size_t behind\)$/ {
        name = $5; sub(/\(.*/, "", name); wrapped++
        print "static unsigned char * " name "_cf4(KernelArena * arena, size_t count, size_t alignment, KernelLmx * owner, size_t behind);"
        print "void cf4_alloc(void *, size_t, void *, void *);"
        print "__attribute__((noinline)) static unsigned char * " name "(KernelArena * arena, size_t count, size_t alignment, KernelLmx * owner, size_t behind) { unsigned char * r = " name "_cf4(arena, count, alignment, owner, behind); cf4_alloc(r, count, __builtin_return_address(0), __builtin_return_address(1)); return r; }"
        print "static unsigned char * " name "_cf4(KernelArena * arena, size_t count, size_t alignment, KernelLmx * owner, size_t behind)"
        next }
    /^static KernelLmx \* l_Records_arena_description_parent_count_c[a-z_]*_[0-9a-f]+\(KernelArena \* arena, KernelLmx \* description, KernelLmx \* parent, size_t count\)$/ {
        name = $4; sub(/\(.*/, "", name); wrapped++
        print "static KernelLmx * " name "_cf4(KernelArena * arena, KernelLmx * description, KernelLmx * parent, size_t count);"
        print "void cf4_list(void *, size_t);"
        print "__attribute__((noinline)) static KernelLmx * " name "(KernelArena * arena, KernelLmx * description, KernelLmx * parent, size_t count) { KernelLmx * r = " name "_cf4(arena, description, parent, count); cf4_list(r, count); return r; }"
        print "static KernelLmx * " name "_cf4(KernelArena * arena, KernelLmx * description, KernelLmx * parent, size_t count)"
        next }
    { print }
    END { if (wrapped != 2) { print "the two functions were not both found: " wrapped > "/dev/stderr"; exit 1 } }' "$FROM/lmx.c" > "$OUT/traced.c" || exit 2
RENAMED="-Dmemcpy=cf4_memcpy -Dmemmove=cf4_memmove -Dmemset=cf4_memset -Dmemcmp=cf4_memcmp -Dmemchr=cf4_memchr -Dstrlen=cf4_strlen -Dstrchr=cf4_strchr -Dstrcmp=cf4_strcmp -Dstrncmp=cf4_strncmp"
HOOKS="-fsanitize=kernel-address --param asan-instrumentation-with-call-threshold=0 --param asan-stack=0 --param asan-globals=0"
gcc -O1 -fno-omit-frame-pointer -fno-optimize-sibling-calls -fno-builtin -no-pie -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0 -pthread -D_GNU_SOURCE -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 \
    $HOOKS $RENAMED -c -o "$OUT/traced.o" "$OUT/traced.c" || exit 2
gcc -O2 -g -c -o "$OUT/trace_rt.o" "$HERE/trace_rt.c" || exit 2
gcc -no-pie -pthread -o "$OUT/lmx" "$OUT/traced.o" "$OUT/trace_rt.o" -latomic -lm || exit 2
cp "$FROM/lmx.c" "$FROM/lmx.lmx" "$OUT/" || exit 2
[ -f "$FROM/lmx.build" ] && cp "$FROM/lmx.build" "$OUT/"
echo "built: $OUT/lmx"
